import { CommonModule } from '@angular/common';
import { HttpClient } from '@angular/common/http';
import { ChangeDetectorRef, Component, OnInit, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';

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
  protected health: any = null;
  protected dashboard: any = null;
  protected question = '';
  protected assistantLoading = false;
  protected assistantResult: any = null;

  constructor(private http: HttpClient, private cdr: ChangeDetectorRef) {}

  ngOnInit(): void {
    this.loadDashboard();
  }

  loadDashboard(): void {
    this.loading = true;
    this.error = '';
    this.http.get<any>(`${this.apiBase}/api/v1/dashboard?days=30`).subscribe({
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
    this.http.get<any>(`${this.apiBase}/health`).subscribe({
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
    this.http.post<any>(`${this.apiBase}/api/v1/assistant/query`, { question, limit: 10 }).subscribe({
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
        };
        this.assistantLoading = false;
        this.cdr.detectChanges();
      },
    });
  }

  asCurrency(value: number): string {
    return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 }).format(value);
  }
}
