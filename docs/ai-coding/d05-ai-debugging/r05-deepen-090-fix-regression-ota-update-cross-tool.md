---
title: "深化：面向OTA 升级的修复验证与回归防复发全流程——跨工具同任务对照"
description: "跨工具同任务对照：围绕「面向OTA 升级的修复验证与回归防复发全流程」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-090-fix-regression-ota-update.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 面向OTA 升级的修复验证与回归防复发全流程——跨工具同任务对照

「深化：面向OTA 升级的修复验证与回归防复发全流程——跨工具同任务对照」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-090）。本页按修复验证与回归防复发组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「保存修复前失败日志与基线指标（补充：见「深化：面向OTA 升级的修复验证与回归防复发全流程——跨工具同任务对照」）。」，核验日期 2026-12-16；算例口径种子 3815 示例：帧长 103 B、CRC16=0x7CB7、RSSI -60 dBm、退避 1 s、输入约 1335 token/输出约 575 token（示例单价折算 USD 0.00109）。

## 工程锚点表：深化：面向OTA 升级的修复验证与回归防…（D05-deepen-090）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D05-deepen-090 |
| 主题焦点 | 跨工具同任务对照：围绕「面向OTA 升级的修复验证与回归防复发全流程」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-090 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D05-deepen-090 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D05-deepen-090 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D05-deepen-090 |
| 验收指标 | 保存修复前失败日志与基线指标。· 记录 D05-deepen-090 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D05-deepen-090 |

## 协议参数与错误码速查：深化：面向OTA 升级的修复验证与回归防复发…（D05-deepen-090）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D05-deepen-090） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3815 示例：帧长 103 B、CRC16=0x7CB7、RSSI -60 dBm、退避 1 s、输入约 1335 token/输出约 575 token（示例单价折算 USD 0.00109） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-090 的版本、链接与复查周期 |

## 可核验事实（10 条）（D05-deepen-090）

- **事实 1：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-deepen-090）
- **事实 2：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-deepen-090）
- **事实 3：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-deepen-090）
- **事实 4：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-deepen-090）
- **事实 5：** OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-deepen-090）
- **事实 6：** 修复前必须先复现失败并保存日志，修复后在同一环境跑同一用例确认由失败变通过。（D05-deepen-090）
- **事实 7：** 改动遵循最小化：只改根因相关代码，不顺手重构无关模块，diff 可逐行解释。（D05-deepen-090）
- **事实 8：** 回归用例应加入自动化测试/CI，覆盖原始故障与至少两个相邻边界。（D05-deepen-090）
- **事实 9：** 验证通过需同时检查错误计数、内存/句柄、功耗或延迟等非功能指标未退化。（D05-deepen-090）
- **事实 10：** 种子 3815 示例：帧长 103 B、CRC16=0x7CB7、RSSI -60 dBm、退避 1 s、输入约 1335 token/输出约 575 token（示例单价折算 USD 0.00109）（D05-deepen-090）

## 工程边界与上下文：深化：面向OTA 升级的修复验证与回归防…（D05-deepen-090）

D05-deepen-090 把「深化：面向OTA 升级的修复验证与回归防复发全流程——跨工具同任务对照」当作可验证工程：对象无线 OTA 升级、签名与回滚，方法修复验证与回归防复发，预算口径种子 3815 示例：帧长 103 B、CRC16=0x7CB7、RSSI -60 dBm、退避 1 s、输入约 1335 token/输出约 575 token（示例单价折算 USD 0.00109）。（记录 S3815-7849/1） 若日志或抓包与预期不符，先复核 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 与版本信息，再调整假设（D05-deepen-090）。（记录 S3815-7849/2）

把以下内容写入 D05-deepen-090 的复现记录：回归用例应加入自动化测试/CI，覆盖原始故障与至少两个相邻边界。（D05-deepen-090）（S3815-7849）。记录 D05-deepen-090 的关键前提：种子 3815 示例：帧长 103 B、CRC16=0x7CB7、RSSI -60 dBm、退避 1 s、输入约 1335 token/输出约 575 token（示例单价折算 USD 0.00109）（D05-deepen-090）；对应 S3815-7849 的证据文件。对 D05-deepen-090 的验收而言，esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE；核对通过后登记 S3815-7849。

结合修复验证与回归防复发，HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启；若与预期不符，按 S3815-7849 回到原始证据定位（D05-deepen-090）。执行修复验证与回归防复发时注意：典型故障现象：OTA 返回 HTTP 404/证书错误；最终由 D05-deepen-090 的清单核验（S3815-7849）。示例值核对行（D05-deepen-090 / S3815-7849）：103 B、CRC16=0x7CB7、-60 dBm、退避 1 s、token 1335/575、费用 USD 0.00109。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「深化：面向OTA 升级的修复验证与回归防复发全流程——跨工具同任务对照」）。（记录 S3815-7849/3） 验收以「保存修复前失败日志与基线指标。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「深化：面向OTA 升级的修复验证与回归防复发全流程——跨工具同任务对照」）。（记录 S3815-7849/4）

把以下内容写入 D05-deepen-090 的复现记录：典型故障现象：新固件启动崩溃后被回滚（S3815-7849）。面向无线 OTA 升级、签名与回滚，日志样例：E (5100) esp_https_ota: Server certificate validation failed；若偏差超阈值，按 D05-deepen-090 的步骤回退（S3815-7849）。复核清单第 D05-deepen-090 项：OTA 分区大小小于新镜像或分区表未更新（编号 S3815-7849）。编号 S3815-7849（D05-deepen-090）的算例条件：CRC16=0x7CB7，帧长 103 B，信号 -60 dBm，重试退避 1 s，预算 1335+575 token（USD 0.00109）。

面向无线 OTA 升级、签名与回滚的「深化：面向OTA 升级的修复验证与回归防复发全流程——跨工具同任务对照」（D05-deepen-090）：先列修复验证与回归防复发的输入/输出与判定阈值，再运行 `idf.py partition-table && idf.py partition-table-flash` 对照结果。（记录 S3815-7849/5） 本页 S3815-7849 复算样例：0x7CB7（CRC16）、103 B 载荷、-60 dBm、1 s、1335/575 token、USD 0.00109，记录于 D05-deepen-090。记录 D05-deepen-090 的下一步：按 `idf.py partition-table && idf.py partition-table-flash` 复跑并保存输出；若仍失败，把 OTA 分区大小小于新镜像或分区表未更新写成最小反例。（记录 S3815-7849/6）

围绕 D05-deepen-090，写入后未调用 esp_ota_set_boot_partition 或未确认有效；该条对应记录编号 S3815-7849。针对修复验证与回归防复发的落地：保存修复前失败日志与基线指标；把 D05-deepen-090 的判定结果写入 S3815-7849。现场记录要点：运行复现脚本 + 回归套件 + 压力/弱网测试；填写时附上 D05-deepen-090 与编号 S3815-7849。

## 实践要点速览（8 条）（D05-deepen-090）

1. **范围与完成定义。** 处理「深化：面向OTA 升级的修复验证与回归防复发全流程——跨工具同任务对照」时先固定完成定义：以 `idf.py partition-table && idf.py partition-table-flash` 复跑并满足「保存修复前失败日志与基线指标。」，改动范围限定在无线 OTA 升级、签名与回滚，不顺手修改无关模块。记录 D05-deepen-090：对象无线 OTA 升级、签名与回滚，方法修复验证与回归防复发，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 把 ESP-IDF OTA 升级文档的适用版本、章节与本地 `idf.py partition-table && idf.py partition-table-flash` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 fix-regression-ota-update-cross-tool，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 3815 示例：帧长 103 B、CRC16=0x7CB7、RSSI -60 dBm、退避 1 s、输入约 1335 token/输出约 575 token（示例单价折算 USD 0.00109）。
3. **事实参数与口径。** 参数与寄存器以 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 为准，写清单位、位宽与条件（如 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-deepen-090：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-deepen-090：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-deepen-090）：保存修复前失败日志与基线指标。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-deepen-090）：OTA 分区大小小于新镜像或分区表未更新；次级风险 HTTPS 服务器证书/时间校验失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3815 示例：帧长 103 B、CRC16=0x7CB7、RSSI -60 dBm、退避 1 s、输入约 1335 token/输出约 575 token（示例单价折算 USD 0.00109） 记录。边界记录（D05-deepen-090）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-deepen-090）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-deepen-090）

以下命令按无线 OTA 升级、签名与回滚与修复验证与回归防复发的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-090）（补充：见「深化：面向OTA 升级的修复验证与回归防复发全流程——跨工具同任务对照」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
idf.py -p /dev/ttyUSB0 monitor
# 修复验证与回归防复发 记录：保存修复前失败日志与基线指标。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 3815 示例：帧长 103 B、CRC16=0x7CB7、RSSI -60 dBm、退避 1 s、输入约 1335 token/输出约 575 token（示例单价折算 USD 0.00109）
sha256sum evidence_D05-deepen-090.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-090）

```text
# 观测点：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查
# 假设 1：OTA 分区大小小于新镜像或分区表未更新
# 假设 2：HTTPS 服务器证书/时间校验失败
# 预期日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff
# 注入/回退：断网 10 s → 采集证据 → 恢复环境
# 判定：从 N-1 升到 N 后重启运行新版本且版本号正确
# 方法要点：保存修复前失败日志与基线指标。；实施最小修复，逐行审查 diff 与副作用。
```

## 记录与判定表（D05-deepen-090）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：面向OTA 升级的修复验证与回归防复发全流程—…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：面向OTA 升级的修复验证与回归防复发全流程—…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：面向OTA 升级的修复验证与回归防复发全流程—…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：面向OTA 升级的修复验证与回归防复发全流程—…」核对：保存修复前失败日志与基线指标。| 是否满足「保存修复前失败日志与基线指标。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-090） |
| 检查维度 5 | 「深化：面向OTA 升级的修复验证与回归防复发全流程—…」核对：实施最小修复，逐行审查 diff 与副作用。| 是否满足「实施最小修复，逐行审查 diff 与副作用。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-090） |

## 成本与时间口径（D05-deepen-090）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1335 token / 输出约 575 token | 按示例单价折算 USD 0.00109；种子 3815 示例：帧长 103 B、CRC16=0x7CB7、RSSI -60 dBm、退避 1 s、输入约 1335 token/输出约 575 token（示例单价折算 USD 0.00109） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -60 dBm，帧长 103 B，CRC16=0x7CB7 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-090 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D05-deepen-090）

- **误区 1：** 把「OTA 分区大小小于新镜像或分区表未更新」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-090）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-090）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D05-deepen-090）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D05-deepen-090）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 HTTPS 服务器证书/时间校验失败，必须保留失败输出与 diff（D05-deepen-090）。纠正：只验证成功路径不跑回归；改了配置未同步文档；临时绕过未登记导致复发（记录 D05-deepen-090）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3815 示例：帧长 103 B、CRC16=0x7CB7、RSSI -60 dBm、退避 1 s、输入约 1335 token/输出约 575 token（示例单价折算 USD 0.00109） 仅作口径说明，上板需仪器与环境记录（D05-deepen-090）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D05-deepen-090）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-090）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-090）。

## 验收核对表（D05-deepen-090）

- [ ] 保存修复前失败日志与基线指标。（D05-deepen-090）
- [ ] 实施最小修复，逐行审查 diff 与副作用。（D05-deepen-090）
- [ ] 运行复现脚本 + 回归套件 + 压力/弱网测试。（D05-deepen-090）
- [ ] 记录根因、修复与复查日期，更新知识库与检查清单。（D05-deepen-090）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D05-deepen-090）
- [ ] 断网/断电注入后设备仍能回滚启动（D05-deepen-090）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-090）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D05-deepen-090）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-090）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-090）

## 关联页面（D05-deepen-090）

- 基础页：[r05-090-fix-regression-ota-update.md](r05-090-fix-regression-ota-update.md)
- 同模块关联：[r05-deepen-026-context-pack-mqtt-tls-routing-context.md](r05-deepen-026-context-pack-mqtt-tls-routing-context.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-deepen-090）

以下来源用于「深化：面向OTA 升级的修复验证与回归防复发全流程——跨工具同任…」 口径核对（记录 D05-deepen-090），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-090）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-090）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-090）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-090）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-090）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-090）

---

**上一篇**：[无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归——版本升级回归](./r05-deepen-089-register-diff-ota-update-upgrade-regression.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[串口 AT 模组与 UART 日志排错的最小可复现构建：AI 辅助调试实战——失败案例复盘](./r05-deepen-091-min-repro-at-uart-failure-postmortem.md)
