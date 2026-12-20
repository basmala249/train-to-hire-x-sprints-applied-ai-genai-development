# Migration Proposal: Modernizing Version Control at NexusFlow AI

**To:** Engineering Leadership & Development Pod Staff

**From:** Basmala, Configuration Management Analyst

**CC:** Elena Rostova, Principal Configuration Manager

**Date:** 12/20/2026

---

## Executive Summary

Every piece of software goes through the same journey, from an idea to something people use every day. At NexusFlow AI, we call this journey the **SDLC** (Software Development Lifecycle). It has seven simple steps:

1. **Requirements:** The customer writes down what they want the software to do.
2. **Analysis:** We read those requirements closely. Customers rarely explain every detail, so we find the missing pieces and ask questions.
3. **Design:** We plan how the software will look and how its parts will fit together, like a drawing of a house before building it.
4. **Implementation:** We write the code that follows the plan.
5. **Testing:** We check that everything works and that the software is ready to be released.
6. **Deployment:** Once it passes our checks, we publish it so people can start using it.
7. **Maintenance:** After release, we keep improving it. We fix problems, make it faster, and add new features.

Here is the important part: **things change at every step.** Documents get updated, code gets rewritten, and tests get added. To keep control, we must always know *what* changed, *who* changed it, and *in which version*. This applies to every kind of file: documents, source code, scripts, and test cases. The tool that tracks these changes is called **version control**.

### The problem today

Our newly joined pod uses an old, **centralized** version control system, where only one person can safely work on a file at a time. In daily life, this causes three problems:

- **Lockouts and waiting:** Engineers must wait for a teammate to finish before they can start, even when their tasks have nothing to do with each other. Files are passed from person to person, and renamed again and again: `report_final`, `report_final_v2`, `report_final_LAST`.
- **Delayed releases:** Every hand-off adds waiting time. As a result, features reach release later than planned.
- **Lost work:** With so many loose copies and no history, nobody can be sure who changed what. If a mistake happens, there is no easy way to go back to an earlier version.

### The solution

We propose moving this pod to **Git**, a *distributed* version control system, hosted on **GitHub**. They are two different things:

- **Git** is the tool on your own computer. It keeps a full copy of the project and records every change.
- **GitHub** is a website where we store a shared copy online, review each other's work, and collaborate as a team.

With Git, everyone works at the same time on their own copy, and the changes are combined later. This removes the waiting, speeds up releases, protects our work, and puts the pod on the same SDLC workflow as every other engineering pod at NexusFlow AI.


## Centralized vs. Distributed Version Control

**Centralized** means there is one single central place (a server) that holds the project and its history. Everyone connects to that one place to get files and to save their work, and they usually have to wait their turn when someone else is working on the same file.

**Distributed** means there is no single place that everything depends on. Every engineer keeps a **full copy** of the project, including its whole history, on their own computer. Everyone works on their own copy at the same time, and the work is shared and combined later through GitHub.

### Benefits of moving to a distributed workflow

1. **Parallel work instead of waiting in line.** Each engineer works on their own copy, so nobody waits for a teammate to finish. This works even when two people are editing the same file. *This directly fixes our lockouts and delayed releases.*
2. **Faster delivery.** Because people no longer wait for each other, tasks finish sooner and features reach release on time.
3. **Work offline.** Since the full project is on your own computer, you can save changes and look at the history without an internet connection. You only need the internet when you share your work.
4. **No single point of failure.** In a centralized system, if the central server breaks, everyone is blocked and work can be lost. With Git, every computer holds a full copy, so the project can always be restored from any of them. *This directly fixes our lost-work problem.*


## Git vs. GitHub

<!-- Explain the distinct difference between the Git command-line tool and GitHub. Ensure the team understands that Git is the local version control engine tracking their code, while GitHub is the cloud hosting platform we use at NexusFlow AI for collaboration, code reviews, and remote storage. -->

### What is Git?

**Git** is a free, open-source **version control system**. It is a program installed on your own computer that keeps track of every change you make to your project. You usually talk to it by typing short commands in the **command line** .

Think of Git as a **camera for your code**. Each time you save your work, Git takes a **snapshot** of the project at that moment. Every snapshot records:

- **what** changed,
- **who** changed it,
- **when** it changed, and
- a short note (called a **commit message**) explaining **why**.

### What is GitHub?

**GitHub** is a **cloud platform** (a website) that stores your Git projects online. When you upload your project to GitHub, it lives in a **remote repository**, which is simply a shared copy of the project on the internet. GitHub is built on top of Git, so the two work together smoothly.

At NexusFlow AI, we use GitHub for three things:

- **Remote storage:** a shared copy of our code that does not depend on anyone's laptop.
- **Collaboration:** teammates download (pull) and upload (push) their work, and see each other's changes.
- **Code reviews:** before changes are accepted, teammates can read them, leave comments, and suggest improvements.

### The difference in one picture

| | Git | GitHub |
|---|---|---|
| What is it? | A tool (software) | A website (cloud platform) |
| Where does it live? | On your own computer | On the internet |
| What is its job? | Track and save every change | Store, share, and review the code |
| Needs internet? | No | Yes |


## The Git File Lifecycle

Git does not save every change automatically. **You decide what gets saved, and when.** To make this possible, every file moves through three places on its way to being saved. Understanding these three places is the key to understanding Git.

> **A simple way to picture it:** imagine you are packing a box to ship.
> - Items lying on your desk = your **working copy**
> - Items you placed inside the box = the **staging area**
> - The box sealed, labeled, and given a tracking number = a **commit**

*(One-time setup before all of this: the project folder must be turned into a Git project. You only do this once per project.)*

### 1. Working copy

This is the **normal folder on your computer** where you create and edit files, using your text editor. Whatever you change here is *not saved in Git yet*.

- A brand-new file is called **untracked**, which means Git can see it but is not watching it yet.
- An existing file that you edited is called **modified**.

### 2. Staging area

This is a **waiting room**. Here you choose *exactly which changes* will go into your next snapshot. This is useful because you can group related changes together (for example, "the login fix") and leave unfinished work out.

- Nothing is permanently saved yet. The staging area is for *preparing*, not for saving.

### 3. Commit

A **commit** is a permanent **snapshot** of everything in the staging area, saved in your local repository (the Git history stored on your own computer).

- Every commit stores **what** changed, **who** changed it, **when**, and a short **message** explaining why.

### Made a mistake? You can step back

At every stage, there is a way back to the last correct version.
This is why Git protects our work: nothing that has been committed is ever lost.

## Daily Git Workflow (Cheat Sheet)

This is the routine every engineer follows. First comes a one-time setup, and then a short loop you repeat every day.

### One-time setup: connect your computer to GitHub

Choose **one** of these two paths:

| Your situation | Commands |
|---|---|
| The project **already exists on GitHub** | `git clone <URL>` copies it to your computer and connects everything for you. |
| The project **is already on your computer** | `git init` turns the folder into a Git project, then `git remote add origin <URL>` connects it to GitHub. |

> `<URL>` is the project's web address on GitHub. `origin` is simply the **nickname** Git gives to that address.

### The daily loop

**Step 1: Work on your own branch, never directly on `main`.**
A **branch** is your own safe copy of the project's timeline, where you can work without touching the stable code.

- Create a new branch and move to it: `git switch -c <branch-name>` Or `git branch <branch-name>`
- Move to a branch that already exists: `git switch <branch-name>`

**Step 2: Get the latest updates, safely.**

```bash
git pull --rebase origin <branch-name>
```

This downloads your teammates' latest work from GitHub. For example, to bring `develop` updates into your feature branch, run `git pull --rebase origin develop`.

*Why `--rebase`?* A normal `git pull` mixes the updates into your work with an extra "merge commit", and over time the history becomes tangled. With `--rebase`, Git:

1. sets your unshared commits aside,
2. downloads the newest team changes, and
3. places your commits back **on top**, one by one.

The result is a clean, straight-line history that is easy to read. *(Tip: commit your work first, and only rebase your own branches.)*

**If Git reports a conflict:** open the marked file, choose which lines to keep, then run:

```bash
git add <file-name>
git rebase --continue
```

**Step 3: Save your work locally (add first, then commit).**

```bash
git add <file-name>      # prepare specific files
git add .                # or prepare ALL changed files
git commit -m "Fix login timeout bug"
```

- `git add` moves your changes to the **staging area** (the waiting room).
- `git commit` saves them as a **snapshot** with a message.
- Keep commit messages **short, clear, and written as a command**, such as "Add login page" or "Fix login timeout bug".

**Step 4: Share your work with the team.**

```bash
git push -u origin <branch-name>    # first time for a new branch
git push                            # every time after that
```

`git push` uploads your commits to GitHub so everyone can see them. The `-u` flag is needed **only once per branch**: it tells Git which GitHub branch to link yours to, so later you can type just `git push`.

### Quick reference

| Goal | Command |
|---|---|
| Get the project from GitHub | `git clone <URL>` |
| Create and move to a new branch | `git switch -c <branch-name>` |
| Download team updates safely | `git pull --rebase origin <branch-name>` |
| Prepare files for saving | `git add <file-name>` or `git add .` |
| Save a snapshot | `git commit -m "Message"` |
| Upload your work to GitHub | `git push` |


## Branching Strategy

### Why do we use branches?

Our live product (the version real users depend on) must always stay **stable**. If someone pushed unfinished or broken code straight into it, the product could break for everyone.

A **branch** solves this. It is your own **private copy of the project's timeline**. You can add features, make mistakes, and run tests there, and nothing you do affects the live product or your teammates until you decide to share it.

### Our two long-lived branches

We use a lightweight strategy with exactly **two** active branches:

| Branch | Purpose | Rule |
|---|---|---|
| `main` | **Stable, production-ready releases.** Whatever is here is what users get. | Only tested, release-ready work is merged here, and only from `develop`. |
| `develop` | **Ongoing feature integration.** This is where finished features are combined and tested together. | Features are merged here first, never straight into `main`. |

Alongside these two, engineers create **short-lived feature branches** (for example `feature/login`). These are temporary: they exist only while a feature is being built, and are deleted after they are merged.

### How a developer works on a feature

1. **Get the latest code.** Start from `develop`:
   `git switch develop` then `git pull --rebase origin develop`
2. **Create your feature branch.**
   `git switch -c feature/login`
3. **Do the work.** Save it in small steps with `git add` and `git commit -m "Add login form"`.
4. **Update before sharing.** Bring in your teammates' latest changes:
   `git pull --rebase origin develop`
5. **Share your branch.**
   `git push -u origin feature/login`
6. **Open a pull request on GitHub.** A **pull request** is a request to merge your branch into `develop`. Teammates review your code, leave comments, and approve it. This is our **code review**, and it catches problems early.
7. **Merge and clean up.** After approval, the feature is merged into `develop` and the feature branch is deleted.

### How `develop` becomes a release

Features keep flowing into `develop`, where they are tested **together**. When `develop` is stable and the team agrees it is ready to ship, it is merged into `main`. That merge is a **release**: `main` now holds the new stable version, ready for deployment.

### What this protects us from

- A broken feature stays on its own branch and **never reaches users**.
- Teammates work **in parallel** without blocking each other.
- Every change is **reviewed** before it is accepted.
- `main` always contains something we can safely release.

### Diagram

The diagram below shows the full flow: two feature branches merge into `develop`, and `develop` is then merged into `main` for a release.

![Branching strategy diagram](branching_strategy_diagram.png)