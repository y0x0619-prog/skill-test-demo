# 要件定義書: シンプルメモアプリ

## 1. 概要 (Overview)
- **背景と課題**: ブラウザで手軽にメモを残したい
- **目的**: localStorageを使ったCRUDメモアプリケーション
- **ターゲット**: 個人利用ユーザー

## 2. スコープ (Scope)
- **In-Scope**: メモの作成、一覧表示、編集、削除
- **Out-of-Scope**: ユーザー認証、サーバーサイド保存

## 4. 機能要件 (Functional Requirements)

### 4.1 機能一覧 (Feature List)
- **[FR-01] メモ一覧表示**: localStorageに保存されたメモをリスト形式で表示する機能。
- **[FR-02] メモ新規作成**: タイトルと本文を入力してメモを新規作成する機能。
- **[FR-03] メモ編集**: 既存メモのタイトルと本文を編集する機能。

## 5. 非機能要件 (Non-Functional Requirements)
- レスポンス: 100ms以内

## 7. 技術スタック (Tech Stack)
- HTML/CSS/JavaScript
- localStorage
