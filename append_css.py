css = """
/* Back Button */
.back-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  background: none;
  border: none;
  color: var(--text-muted);
  font-size: 0.95rem;
  font-weight: 500;
  cursor: pointer;
  padding: 0.5rem 0.25rem;
  margin-bottom: 1rem;
  transition: all 0.2s ease-in-out;
}

.back-btn:hover {
  color: var(--primary);
  transform: translateX(-4px);
}

.back-icon {
  transition: transform 0.2s ease-in-out;
}

.back-btn:hover .back-icon {
  transform: translateX(-2px);
}
"""
with open("c:/Users/Asus/OneDrive/Desktop/scheme/frontend/src/index.css", "a") as f:
    f.write(css)
