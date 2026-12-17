---
title: "深化：易变信息巡查：OTA 升级 R05 实战——失败案例复盘"
description: "失败案例复盘：围绕「易变信息巡查：OTA 升级 R05 实战」补充 无线 OTA 升级、签名与回滚 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d20", "round/r05", "维护与误区", "深化", "r05-独立深化", "ota-update", "topic/ota"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R05
base_page: "d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：易变信息巡查：OTA 升级 R05 实战——失败案例复盘

「深化：易变信息巡查：OTA 升级 R05 实战——失败案例复盘」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D20-deepen-001）。 本页按 失败案例复盘 组织：验收命令为 `python3 tools/volatile_patrol.py --older-than 60`，通过标准为「巡查清单有日期/结果」，核验日期 2026-12-16；算例口径 种子 344 示例：帧长 112 B、CRC16=0x85D8、RSSI -54 dBm、退避 16 s、输入约 664 token/输出约 464 token（示例单价折算 USD 0.000756）。

## 事实与参数锚点：深化：易变信息巡查：OTA 升级 R05…（D20-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D20-deepen-001 |
| 主题焦点 | 失败案例复盘：围绕「易变信息巡查：OTA 升级 R05 实战」补充 无线 OTA 升级、签名与回滚 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D20-deepen-001 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D20-deepen-001 |
| 寄存器/环境/约束 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… · 记录 D20-deepen-001 |
| 主验证命令 | `python3 tools/volatile_patrol.py --older-than 60` · 记录 D20-deepen-001 |
| 验收指标 | 巡查清单有日期/结果 · 记录 D20-deepen-001 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D20-deepen-001 |

## 关键字段与命令速查表：深化：易变信息巡查：OTA 升级 R05…（D20-deepen-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D20-deepen-001） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 344 示例：帧长 112 B、CRC16=0x85D8、RSSI -54 dBm、退避 16 s、输入约 664 token/输出约 464 token（示例单价折算 USD 0.000756） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D20-deepen-001 的版本、链接与复查周期 |

## 具体事实（10 项）（D20-deepen-001）

- **事实 1：** 易变清单：AI 工具/模型价格与套餐、版本号、许可证、数据条款、API 弃用、官方文档链接。（D20-deepen-001）
- **事实 2：** 巡查频率：价格/条款 30–90 天，版本更新按发布节奏，链接每月检查。（D20-deepen-001）
- **事实 3：** 修订时保留旧结论与修订日期/原因，页面追加修订说明。（D20-deepen-001）
- **事实 4：** 无法访问的链接标注状态并换官方镜像/存档，禁止静默删除。（D20-deepen-001）
- **事实 5：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D20-deepen-001）
- **事实 6：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end() 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D20-deepen-001）
- **事实 7：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback() 才算确认，否则重启回滚。（D20-deepen-001）
- **事实 8：** esp_ota_get_state_partition() 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D20-deepen-001）
- **事实 9：** 按周期复查价格/版本/许可/政策/链接并修订留痕：本页采用 无线 OTA 升级、签名与回滚 作为落地对象，示例值均标注条件（D20-deepen-001）
- **事实 10：** 种子 344 示例：帧长 112 B、CRC16=0x85D8、RSSI -54 dBm、退避 16 s、输入约 664 token/输出约 464 token（示例单价折算 USD 0.000756）（D20-deepen-001）

## 对象拆解与边界：深化：易变信息巡查：OTA 升级 R05…（D20-deepen-001）

本页 D20-deepen-001 处理「深化：易变信息巡查：OTA 升级 R05 实战——失败案例复盘」，对象锁定为 无线 OTA 升级、签名与回滚，方法以 失败案例复盘 为主线，先固定 种子 344 示例：帧长 112 B、CRC16=0x85D8、RSSI -54 dBm、退避 16 s、输入约 664 token/输出约 464 token（示例单价折算 USD 0.000756）。（记录 S0344-9507/1） 关键参数包括 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，寄存器/协议字段涉及 esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S0344-9507/2）

检查 D20-deepen-001 时不要漏掉：典型故障现象：OTA 返回 HTTP 404/证书错误；把它对应到编号 S0344-9507 的命令输出。 在 D20-deepen-001 的证据表中补一行：典型故障现象：新固件启动崩溃后被回滚（编号 S0344-9507）。 具体到 D20-deepen-001：日志样例：E (5100) esp_https_ota: Server certificate validation failed。

从风险控制角度，日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB；在 D20-deepen-001 中把它写成失败注入或回归用例（S0344-9507）。 执行 失败案例复盘 时注意：逐项打开官方来源核对并记录；最终由 D20-deepen-001 的清单核验（S0344-9507）。 示例值核对行（D20-deepen-001 / S0344-9507）：112 B、CRC16=0x85D8、-54 dBm、退避 16 s、token 664/464、费用 USD 0.000756。

把正常与异常现象都转为可判定条目，并保存到 无线 OTA 升级、签名与回滚 的证据目录；参数 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…（补充：见「深化：易变信息巡查：OTA 升级 R05 实战——失败案例复盘」）。（记录 S0344-9507/3） 记录 D20-deepen-001 的下一步：按 `python3 tools/volatile_patrol.py --older-than 60` 复跑并保存输出；若仍失败，把 长期不复查沿用旧价格 写成最小反例。（记录 S0344-9507/4）

本页证据要求写明：巡查频率：价格/条款 30–90 天，版本更新按发布节奏，链接每月检查。（D20-deepen-001），并据此记录 S0344-9507。 结合 无线 OTA 升级、签名与回滚 的现场条件，无法访问的链接标注状态并换官方镜像/存档，禁止静默删除。（D20-deepen-001）；在 D20-deepen-001 中以 `python3 tools/volatile_patrol.py --older-than 60` 复验并登记 S0344-9507。 工作底稿里应保留这一条：ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end() 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED（补充：见「深化：易变信息巡查：OTA 升级 R05 实战——失败案例复盘」）。（D20-deepen-001）（D20-deepen-001 / S0344-9507）。 记录 D20-deepen-001/S0344-9507 的示例参数：112 B 帧、0x85D8 校验、-54 dBm、16 s 退避、664/464 token（USD 0.000756）。

对「深化：易变信息巡查：OTA 升级 R05 实战——失败案例复盘」而言（D20-deepen-001），最省时间的顺序是先核对 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，再按 失败案例复盘 执行并保留 `python3 tools/volatile_patrol.py --older-than 60` 的原始输出。（记录 S0344-9507/5） 对 D20-deepen-001 的预算口径（S0344-9507）：输入 664 token、输出 464 token、折算 USD 0.000756；伴随 0x85D8/112 B/-54 dBm/16 s 的复算参数。 验收以「巡查清单有日期/结果」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S0344-9507/6）

复核 D20-deepen-001 时逐字确认：esp_ota_get_state_partition() 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D20-deepen-001）（S0344-9507）。 结合 失败案例复盘，种子 344 示例：帧长 112 B、CRC16=0x85D8、RSSI -54 dBm、退避 16 s、输入约 664 token/输出约 464 token（示例单价折算 USD 0.000756）（D20-deepen-001）；若与预期不符，按 S0344-9507 回到原始证据定位（D20-deepen-001）。 具体到 D20-deepen-001：esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE。

## 实践要点速览（8 条）（D20-deepen-001）

1. **范围与完成定义。** 处理「深化：易变信息巡查：OTA 升级 R05 实战——失败案例复盘」时先固定完成定义：以 `python3 tools/volatile_patrol.py --older-than 60` 复跑并满足「巡查清单有日期/结果」，改动范围限定在 无线 OTA 升级、签名与回滚，不顺手修改无关模块。 记录 D20-deepen-001：对象 无线 OTA 升级、签名与回滚，方法 失败案例复盘，验收命令 `python3 tools/volatile_patrol.py --older-than 60`。
2. **输入证据与上下文。** 把 ESP-IDF OTA 升级文档 的适用版本、章节与本地 `python3 tools/volatile_patrol.py --older-than 60` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 volatile-info-patrol-failure-postmortem，来源锚点 ESP-IDF OTA 升级文档，算例/预算 种子 344 示例：帧长 112 B、CRC16=0x85D8、RSSI -54 dBm、退避 16 s、输入约 664 token/输出约 464 token（示例单价折算 USD 0.000756）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 344 示例：帧长 112 B、CRC16=0x85D8、RSSI -54 dBm、退避 16 s、输入约 664 token/输出约 464 token（示例单价折算 USD 0.000756） 仅用于说明计算口径。 核验口径 D20-deepen-001：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D20-deepen-001：先执行 `python3 tools/volatile_patrol.py --older-than 60` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D20-deepen-001）：巡查清单有日期/结果；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D20-deepen-001）：长期不复查沿用旧价格；次级风险 改了结论不留痕。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D20-deepen-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D20-deepen-001）：下次重跑 `python3 tools/volatile_patrol.py --older-than 60`，更新来源日期与遗留项清单。

## 可执行示例与模板（D20-deepen-001）

以下命令按 无线 OTA 升级、签名与回滚 与 失败案例复盘 的路径改写后执行，输出与版本需保存到证据目录（记录 D20-deepen-001）（补充：见「深化：易变信息巡查：OTA 升级 R05 实战——失败案例复盘」）。

```bash
python3 tools/volatile_patrol.py --older-than 60
curl -sIL -m 15 https://docs.anthropic.com/en/docs/claude-code/overview | head -5
python3 tools/link_check.py docs/ai-coding/
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
# 证据保存与校验：种子 344 示例：帧长 112 B、CRC16=0x85D8、RSSI -54 dBm、退避 16 s、输入约 664 token/输出约 464 token（示例单价折算 USD 0.000756）
sha256sum evidence_D20-deepen-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D20-deepen-001）

```json
{
  "topic": "volatile-info-patrol",
  "domain": "ota-update",
  "steps": [
    "生成待查清单（上次核验日期排序）。",
    "逐项打开官方来源核对并记录。"
  ],
  "checks": [
    "巡查清单有日期/结果",
    "差异修订留痕",
    "链接状态记录"
  ],
  "source": "ESP-IDF OTA 升级文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D20-deepen-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：易变信息巡查：OTA 升级 R05…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：易变信息巡查：OTA 升级 R05…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：易变信息巡查：OTA 升级 R05…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：易变信息巡查：OTA 升级 R05…」核对：巡查清单有日期/结果 | 是否满足「巡查清单有日期/结果」 | 命令 `python3 tools/volatile_patrol.py… | 通过 / 需复核（D20-deepen-001） |
| 检查维度 5 | 「深化：易变信息巡查：OTA 升级 R05…」核对：差异修订留痕 | 是否满足「差异修订留痕」 | 命令 `python3 tools/volatile_patrol.py… | 通过 / 需复核（D20-deepen-001） |

## 资源与成本口径（D20-deepen-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 664 token / 输出约 464 token | 按示例单价折算 USD 0.000756；种子 344 示例：帧长 112 B、CRC16=0x85D8、RSSI -54 dBm、退避 16 s、输入约 664 token/输出约 464 token（示例单价折算 USD 0.000756） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -54 dBm，帧长 112 B，CRC16=0x85D8 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D20-deepen-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D20-deepen-001）

- **误区 1：** 把「长期不复查沿用旧价格」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D20-deepen-001）。 纠正：改了结论不留痕（记录 D20-deepen-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档 的适用版本/章节需与 无线 OTA 升级、签名与回滚 匹配（D20-deepen-001）。 纠正：链接失效不处理（记录 D20-deepen-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 改了结论不留痕，必须保留失败输出与 diff（D20-deepen-001）。 纠正：把个人博客当官方来源（记录 D20-deepen-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 344 示例：帧长 112 B、CRC16=0x85D8、RSSI -54 dBm、退避 16 s、输入约 664 token/输出约 464 token（示例单价折算 USD 0.000756） 仅作口径说明，上板需仪器与环境记录（D20-deepen-001）。 纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D20-deepen-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D20-deepen-001）。 纠正：HTTPS 服务器证书/时间校验失败（记录 D20-deepen-001）。

## 放行检查（D20-deepen-001）

- [ ] 巡查清单有日期/结果（D20-deepen-001）
- [ ] 差异修订留痕（D20-deepen-001）
- [ ] 链接状态记录（D20-deepen-001）
- [ ] 台账更新（D20-deepen-001）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D20-deepen-001）
- [ ] 断网/断电注入后设备仍能回滚启动（D20-deepen-001）
- [ ] 已保存 `python3 tools/volatile_patrol.py --older-than 60` 的原始输出、退出码与版本/日期（2026-12-16）（D20-deepen-001）
- [ ] 已核对 ESP-IDF OTA 升级文档 的适用版本/章节并标注来源（D20-deepen-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D20-deepen-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D20-deepen-001）

## 相关条目（D20-deepen-001）

- R05 基础页：[r05-001-volatile-info-patrol.md](r05-001-volatile-info-patrol.md)
- 同模块关联：[r05-deepen-009-doc-revision-cadence-team-seat.md](r05-deepen-009-doc-revision-cadence-team-seat.md)
- 跨模块阅读 D03：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)

## 来源与核验日期（D20-deepen-001）

以下来源用于「深化：易变信息巡查：OTA 升级 R05 实战——失败案例复盘」R05 口径核对（记录 D20-deepen-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-001）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-001）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-001）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-001）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-001）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-001）
