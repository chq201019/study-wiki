---
title: "深化：R05 专题：文档复查节奏与责任人（OTA 升级）——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕「R05 专题：文档复查节奏与责任人（OTA 升级）」补充 无线 OTA 升级、签名与回滚 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d20", "round/r05", "维护与误区", "深化", "r05-独立深化", "ota-update", "topic/ota"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R05
base_page: "d20-maintenance-antipatterns/r05-009-doc-revision-cadence.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R05 专题：文档复查节奏与责任人（OTA 升级）——团队席位、成本与退出迁移

「深化：R05 专题：文档复查节奏与责任人（OTA 升级）——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D20-deepen-009）。 本页按 团队席位、成本与退出迁移 组织：验收命令为 `python3 tools/review_calendar.py --overdue`，通过标准为「页面有易变等级/owner」，核验日期 2026-12-16；算例口径 种子 1120 示例：帧长 48 B、CRC16=0x6660、RSSI -60 dBm、退避 1 s、输入约 1440 token/输出约 280 token（示例单价折算 USD 0.000768）。

## 场景锚点与输入事实：深化：R05 专题：文档复查节奏与责任人…（D20-deepen-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D20-deepen-009 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕「R05 专题：文档复查节奏与责任人（OTA 升级）」补充 无线 OTA 升级、签名与回滚 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D20-deepen-009 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D20-deepen-009 |
| 寄存器/环境/约束 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… · 记录 D20-deepen-009 |
| 主验证命令 | `python3 tools/review_calendar.py --overdue` · 记录 D20-deepen-009 |
| 验收指标 | 页面有易变等级/owner · 记录 D20-deepen-009 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D20-deepen-009 |

## 关键字段与命令速查表：深化：R05 专题：文档复查节奏与责任人…（D20-deepen-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D20-deepen-009） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1120 示例：帧长 48 B、CRC16=0x6660、RSSI -60 dBm、退避 1 s、输入约 1440 token/输出约 280 token（示例单价折算 USD 0.000768） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D20-deepen-009 的版本、链接与复查周期 |

## 数据与来源事实（D20-deepen-009）

- **事实 1：** 内容分级：稳定原理（低）、版本相关（中）、价格许可政策（高），对应复查周期 12/6/1–3 个月。（D20-deepen-009）
- **事实 2：** 每篇页面有 owner 与 next_review 字段/台账。（D20-deepen-009）
- **事实 3：** 逾期自动提醒并在周报中列出。（D20-deepen-009）
- **事实 4：** 复查结果记录（无需修改也记录核验日期与来源）。（D20-deepen-009）
- **事实 5：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D20-deepen-009）
- **事实 6：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end() 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D20-deepen-009）
- **事实 7：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback() 才算确认，否则重启回滚。（D20-deepen-009）
- **事实 8：** esp_ota_get_state_partition() 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D20-deepen-009）
- **事实 9：** 为不同易变等级内容设定复查周期、责任人与逾期提醒：本页采用 无线 OTA 升级、签名与回滚 作为落地对象，示例值均标注条件（D20-deepen-009）
- **事实 10：** 种子 1120 示例：帧长 48 B、CRC16=0x6660、RSSI -60 dBm、退避 1 s、输入约 1440 token/输出约 280 token（示例单价折算 USD 0.000768）（D20-deepen-009）

## 工程场景与边界条件：深化：R05 专题：文档复查节奏与责任人…（D20-deepen-009）

把「深化：R05 专题：文档复查节奏与责任人（OTA 升级）——团队席位、成本与退出迁移」当作一次可复跑的小工程（D20-deepen-009）：对象 无线 OTA 升级、签名与回滚，关键约束 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，并用 团队席位、成本与退出迁移 固定变量。（记录 S1120-1417/1） 团队复用时把本页的检查清单和模板放入 无线 OTA 升级、签名与回滚 的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S1120-1417/2）

复核清单第 D20-deepen-009 项：典型故障现象：新固件启动崩溃后被回滚（编号 S1120-1417）。 检查 D20-deepen-009 时不要漏掉：日志样例：E (5100) esp_https_ota: Server certificate validation failed；把它对应到编号 S1120-1417 的命令输出。 具体到 D20-deepen-009：无 owner 导致无人复查。

结合 团队席位、成本与退出迁移，页面有易变等级/owner；若与预期不符，按 S1120-1417 回到原始证据定位（D20-deepen-009）。 针对 团队席位、成本与退出迁移 的落地：内容分级：稳定原理（低）、版本相关（中）、价格许可政策（高），对应复查周期 12/6/1–3 个月。（D20-deepen-009）；把 D20-deepen-009 的判定结果写入 S1120-1417。 对 D20-deepen-009 的预算口径（S1120-1417）：输入 1440 token、输出 280 token、折算 USD 0.000768；伴随 0x6660/48 B/-60 dBm/1 s 的复算参数。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「深化：R05 专题：文档复查节奏与责任人（OTA 升级）——团队席位、成本与退出迁移」）。（记录 S1120-1417/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S1120-1417/4）

具体到 D20-deepen-009：逾期自动提醒并在周报中列出。（D20-deepen-009）。 面向 无线 OTA 升级、签名与回滚 的交叉验证：ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D20-deepen-009），与 S1120-1417 对应的日志/抓包时间窗一并归档（D20-deepen-009）。 现场核对项（D20-deepen-009）：启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback() 才算确认，否则重启回滚（补充：见「深化：R05 专题：文档复查节奏与责任人（OTA 升级）——团队席位、成本与退出迁移」）。（D20-deepen-009），同时保留 S1120-1417 的原始输出。 示例值核对行（D20-deepen-009 / S1120-1417）：48 B、CRC16=0x6660、-60 dBm、退避 1 s、token 1440/280、费用 USD 0.000768。

D20-deepen-009 记录的对象为 无线 OTA 升级、签名与回滚，主验证命令 `python3 tools/review_calendar.py --overdue`；本文用 团队席位、成本与退出迁移 组织事实、操作与反例，种子 1120 示例：帧长 48 B、CRC16=0x6660、RSSI -60 dBm、退避 1 s、输入约 1440 token/输出约 280 token（示例单价折算 USD 0.000768）。（记录 S1120-1417/5） 对 D20-deepen-009 的预算口径（S1120-1417）：输入 1440 token、输出 280 token、折算 USD 0.000768；伴随 0x6660/48 B/-60 dBm/1 s 的复算参数。 记录 D20-deepen-009 的下一步：按 `python3 tools/review_calendar.py --overdue` 复跑并保存输出；若仍失败，把 无 owner 导致无人复查 写成最小反例。（记录 S1120-1417/6）

在 D20-deepen-009 的核查（编号 S1120-1417）中，为不同易变等级内容设定复查周期、责任人与逾期提醒：本页采用 无线 OTA 升级、签名与回滚 作为落地对象，示例值均标注条件（D20-deepen-009）。 面向 无线 OTA 升级、签名与回滚 的交叉验证：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间，与 S1120-1417 对应的日志/抓包时间窗一并归档（D20-deepen-009）。 现场核对项（D20-deepen-009）：HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启，同时保留 S1120-1417 的原始输出。

## 操作要点（8 条）（D20-deepen-009）

1. **范围与完成定义。** 处理「深化：R05 专题：文档复查节奏与责任人（OTA 升级）——团队席位、成本与退出迁移」时先固定完成定义：以 `python3 tools/review_calendar.py --overdue` 复跑并满足「页面有易变等级/owner」，改动范围限定在 无线 OTA 升级、签名与回滚，不顺手修改无关模块。 记录 D20-deepen-009：对象 无线 OTA 升级、签名与回滚，方法 团队席位、成本与退出迁移，验收命令 `python3 tools/review_calendar.py --overdue`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 doc-revision-cadence-team-seat，来源锚点 ESP-IDF OTA 升级文档，算例/预算 种子 1120 示例：帧长 48 B、CRC16=0x6660、RSSI -60 dBm、退避 1 s、输入约 1440 token/输出约 280 token（示例单价折算 USD 0.000768）。
3. **事实参数与口径。** 参数与寄存器以 esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 为准，写清单位、位宽与条件（如 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…）；涉及写 1 清除/只读位需回读确认。 核验口径 D20-deepen-009：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D20-deepen-009：先执行 `python3 tools/review_calendar.py --overdue` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 页面有易变等级/owner 与异常路径；保留 `python3 tools/review_calendar.py --overdue` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D20-deepen-009）：页面有易变等级/owner；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D20-deepen-009）：无 owner 导致无人复查；次级风险 周期一刀切浪费/漏查。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D20-deepen-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D20-deepen-009）：下次重跑 `python3 tools/review_calendar.py --overdue`，更新来源日期与遗留项清单。

## 可执行示例与模板（D20-deepen-009）

以下命令按 无线 OTA 升级、签名与回滚 与 团队席位、成本与退出迁移 的路径改写后执行，输出与版本需保存到证据目录（记录 D20-deepen-009）（补充：见「深化：R05 专题：文档复查节奏与责任人（OTA 升级）——团队席位、成本与退出迁移」）。

```bash
python3 tools/review_calendar.py --overdue
grep -rn 'verified_at:' docs/ai-coding/ | head -5
python3 tools/review_stats.py --quarter 2026Q4
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
# 证据保存与校验：种子 1120 示例：帧长 48 B、CRC16=0x6660、RSSI -60 dBm、退避 1 s、输入约 1440 token/输出约 280 token（示例单价折算 USD 0.000768）
sha256sum evidence_D20-deepen-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D20-deepen-009）

```json
{
  "topic": "doc-revision-cadence",
  "domain": "ota-update",
  "steps": [
    "给页面打易变等级并分配 owner。",
    "配置台账/提醒。"
  ],
  "checks": [
    "页面有易变等级/owner",
    "逾期清单可见",
    "复查有日期/来源"
  ],
  "source": "ESP-IDF OTA 升级文档",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D20-deepen-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：R05 专题：文档复查节奏与责任人（OTA…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：R05 专题：文档复查节奏与责任人（OTA…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：R05 专题：文档复查节奏与责任人（OTA…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：R05 专题：文档复查节奏与责任人（OTA…」核对：页面有易变等级/owner | 是否满足「页面有易变等级/owner」 | 命令 `python3 tools/review_calendar.py --overdue`… | 通过 / 需复核（D20-deepen-009） |
| 检查维度 5 | 「深化：R05 专题：文档复查节奏与责任人（OTA…」核对：逾期清单可见 | 是否满足「逾期清单可见」 | 命令 `python3 tools/review_calendar.py --overdue`… | 通过 / 需复核（D20-deepen-009） |

## 成本与时间口径（D20-deepen-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1440 token / 输出约 280 token | 按示例单价折算 USD 0.000768；种子 1120 示例：帧长 48 B、CRC16=0x6660、RSSI -60 dBm、退避 1 s、输入约 1440 token/输出约 280 token（示例单价折算 USD 0.000768） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -60 dBm，帧长 48 B，CRC16=0x6660 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D20-deepen-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D20-deepen-009）

- **误区 1：** 把「无 owner 导致无人复查」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D20-deepen-009）。 纠正：周期一刀切浪费/漏查（记录 D20-deepen-009）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档 的适用版本/章节需与 无线 OTA 升级、签名与回滚 匹配（D20-deepen-009）。 纠正：逾期无提醒（记录 D20-deepen-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 周期一刀切浪费/漏查，必须保留失败输出与 diff（D20-deepen-009）。 纠正：复查不记录日期（记录 D20-deepen-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1120 示例：帧长 48 B、CRC16=0x6660、RSSI -60 dBm、退避 1 s、输入约 1440 token/输出约 280 token（示例单价折算 USD 0.000768） 仅作口径说明，上板需仪器与环境记录（D20-deepen-009）。 纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D20-deepen-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D20-deepen-009）。 纠正：HTTPS 服务器证书/时间校验失败（记录 D20-deepen-009）。

## 验收核对表（D20-deepen-009）

- [ ] 页面有易变等级/owner（D20-deepen-009）
- [ ] 逾期清单可见（D20-deepen-009）
- [ ] 复查有日期/来源（D20-deepen-009）
- [ ] 完成率统计（D20-deepen-009）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D20-deepen-009）
- [ ] 断网/断电注入后设备仍能回滚启动（D20-deepen-009）
- [ ] 已保存 `python3 tools/review_calendar.py --overdue` 的原始输出、退出码与版本/日期（2026-12-16）（D20-deepen-009）
- [ ] 已核对 ESP-IDF OTA 升级文档 的适用版本/章节并标注来源（D20-deepen-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D20-deepen-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D20-deepen-009）

## 延伸阅读（D20-deepen-009）

- R05 基础页：[r05-009-doc-revision-cadence.md](r05-009-doc-revision-cadence.md)
- 同模块关联：[r05-deepen-008-sdk-version-watch-routing-context.md](r05-deepen-008-sdk-version-watch-routing-context.md)
- 跨模块阅读 D03：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)

## 来源与核验日期（D20-deepen-009）

以下来源用于「深化：R05 专题：文档复查节奏与责任人（OTA 升级…」R05 口径核对（记录 D20-deepen-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-009）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-009）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-009）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-009）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-009）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-009）
