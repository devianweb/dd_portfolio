import { ComponentFixture, TestBed } from '@angular/core/testing';

import { ProjectsComponent } from './projects.component';

describe('ProjectsComponent', () => {
  let fixture: ComponentFixture<ProjectsComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      declarations: [ProjectsComponent],
    }).compileComponents();

    fixture = TestBed.createComponent(ProjectsComponent);
    fixture.detectChanges();
  });

  it('shows SkirmishLab first, linking out in a new tab with its disclaimer', () => {
    const card = (fixture.nativeElement as HTMLElement).querySelector(
      '.card'
    ) as HTMLAnchorElement;
    expect(card.querySelector('.card-title')?.textContent).toContain('SkirmishLab');
    expect(card.href).toContain('https://skirmishlab.duskwood.design');
    expect(card.target).toBe('_blank');
    expect(card.rel).toContain('noopener');
    expect(card.textContent).toContain('unofficial fan project');
  });

  it('includes Low-Poly Art Pipeline linking to its GitHub repository', () => {
    const cards = Array.from(
      (fixture.nativeElement as HTMLElement).querySelectorAll('.card')
    ) as HTMLAnchorElement[];
    const pipelineCard = cards.find((c) =>
      c.querySelector('.card-title')?.textContent?.includes('Low-Poly Art Pipeline')
    );
    expect(pipelineCard).toBeTruthy();
    expect(pipelineCard?.href).toBe(
      'https://github.com/devianweb/lowpoly-art-pipeline'
    );
    expect(pipelineCard?.target).toBe('_blank');
    expect(pipelineCard?.rel).toContain('noopener');
  });

  it('includes Ashenfall as a non-linked in-development card', () => {
    const cards = Array.from(
      (fixture.nativeElement as HTMLElement).querySelectorAll('.card')
    );
    const ashenfallCard = cards.find((c) =>
      c.querySelector('.card-title')?.textContent?.includes('Ashenfall')
    );
    expect(ashenfallCard).toBeTruthy();
    expect(ashenfallCard?.tagName.toLowerCase()).toBe('article');
    expect(ashenfallCard?.querySelector('.external')).toBeNull();
    expect(ashenfallCard?.textContent).toContain('In development');
  });
});
