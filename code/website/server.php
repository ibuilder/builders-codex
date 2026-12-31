<?php
// server.php - the same back end in PHP.   php -S localhost:5000 -t public server.php
if (!str_starts_with($_SERVER["REQUEST_URI"], "/api/rfis")) return false;     // the public folder handles the pages
$db = new PDO("sqlite:" . __DIR__ . "/rfis.db");
$db->exec("CREATE TABLE IF NOT EXISTS rfis (no INTEGER PRIMARY KEY, subject TEXT NOT NULL, opened TEXT DEFAULT CURRENT_DATE)");
header("Content-Type: application/json");

if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $subject = trim(json_decode(file_get_contents("php://input"), true)["subject"] ?? "");
    if ($subject === "") { http_response_code(400); echo json_encode(["error" => "An RFI needs a question"]); return; }
    $db->prepare("INSERT INTO rfis (subject) VALUES (?)")->execute([$subject]);
    http_response_code(201);
    echo json_encode(["ok" => true]);
    return;
}
$rows = $db->query("SELECT no, subject, CAST(julianday('now') - julianday(opened) AS INTEGER) AS days FROM rfis ORDER BY no");
echo json_encode($rows->fetchAll(PDO::FETCH_ASSOC));
