import { CommonModule } from '@angular/common';
import { HttpClient } from '@angular/common/http';
import { ChangeDetectorRef, Component, OnInit, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';

interface DashboardTrend {
  date: string;
  revenue: number;
  sales_count: number;
}

interface DashboardProduct {
  name: string;
  revenue: number;
  units_sold: number;
}

interface DashboardBranch {
  name: string;
  revenue: number;
  sales_count: number;
}

interface DashboardData {
  source: 'fictional-demo';
  summary: {
    total_revenue: number;
    total_sales: number;
    average_ticket: number;
  };
  trends: DashboardTrend[];
  top_products: DashboardProduct[];
  branches: DashboardBranch[];
}

type AssistantValue = string | number | null;
type AssistantRow = Record<string, AssistantValue>;

interface AssistantResponse {
  answer: string;
  mode: 'demo' | 'tiger-mcp' | 'direct-postgres' | 'error';
  source: string;
  data: AssistantRow[];
  sql: string | null;
  execution_ms: number;
}

@Component({
  selector: 'app-root',
  imports: [CommonModule, FormsModule],
  templateUrl: './app.html',
  styleUrl: './app.scss'
})
export class App implements OnInit {
  private readonly apiBase = '';

  protected readonly title = signal('Tiger AI Data Assistant');
  protected darkMode = false;
  protected activeView = 'dashboard';
  protected loading = true;
  protected error = '';
  protected health: { tiger_cloud_connected: boolean } | null = null;
  protected dashboard: DashboardData | null = null;
  protected question = '';
  protected assistantLoading = false;
  protected assistantResult: AssistantResponse | null = null;

  constructor(private http: HttpClient, private cdr: ChangeDetectorRef) {}

  ngOnInit(): void {
    this.loadDashboard();
  }

  loadDashboard(): void {
    this.loading = true;
    this.error = '';
    this.http.get<DashboardData>(`${this.apiBase}/api/v1/dashboard?days=30`).subscribe({
      next: (data) => {
        this.dashboard = data;
        this.loading = false;
        this.cdr.detectChanges();
      },
      error: () => {
        this.error = 'Unable to reach the analytics API.';
        this.loading = false;
        this.cdr.detectChanges();
      },
    });
    this.http.get<{ tiger_cloud_connected: boolean }>(`${this.apiBase}/health`).subscribe({
      next: (data) => {
        this.health = data;
        this.cdr.detectChanges();
      },
    });
  }

  setView(view: string): void {
    this.activeView = view;
  }

  toggleTheme(): void {
    this.darkMode = !this.darkMode;
  }

  askAssistant(): void {
    const question = this.question.trim();
    if (question.length < 3) return;
    this.assistantLoading = true;
    this.assistantResult = null;
    this.http.post<AssistantResponse>(`${this.apiBase}/api/v1/assistant/query`, { question, limit: 10 }).subscribe({
      next: (result) => {
        this.assistantResult = result;
        this.assistantLoading = false;
        this.cdr.detectChanges();
      },
      error: () => {
        this.assistantResult = {
          answer: 'The assistant request failed. Verify the API is running.',
          mode: 'error',
          source: 'unavailable',
          data: [],
          sql: null,
          execution_ms: 0,
        };
        this.assistantLoading = false;
        this.cdr.detectChanges();
      },
    });
  }

  asCurrency(value: number): string {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    }).format(value);
  }

  barHeight(value: number): number {
    const maxRevenue = Math.max(...(this.dashboard?.trends.map((row) => row.revenue) ?? [0]));
    return maxRevenue > 0 ? Math.max(4, (value / maxRevenue) * 100) : 0;
  }

  assistantColumns(row: AssistantRow): string[] {
    return Object.keys(row);
  }

  assistantValue(row: AssistantRow, column: string): string {
    const value = row[column];
    if (value === null || value === undefined) return '—';
    if (column === 'revenue') return this.asCurrency(Number(value));
    if (column === 'hour') return `${String(value).padStart(2, '0')}:00`;
    return String(value);
  }

  assistantColumnLabel(column: string): string {
    return column.replaceAll('_', ' ');
  }
}
