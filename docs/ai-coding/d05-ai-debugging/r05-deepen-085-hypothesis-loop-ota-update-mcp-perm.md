---
title: "深化：无线 OTA 升级、签名与回滚的假设清单与单变量实验：AI 辅助调试实战——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕「无线 OTA 升级、签名与回滚的假设清单与单变量实验：AI 辅助调试实战」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-085-hypothesis-loop-ota-update.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 无线 OTA 升级、签名与回滚的假设清单与单变量实验：AI 辅助调试实战——MCP 工具权限与数据外发

「深化：无线 OTA 升级、签名与回滚的假设清单与单变量实验：AI 辅助调试实战——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-085）。本页按假设清单与单变量实验组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）（补充：见「深化：无线 OTA 升级、签名与回滚的假设清单与单变量实验：AI 辅助调试实战——MCP 工具权限与数据外发」）。」，核验日期 2026-12-16；算例口径种子 3330 示例：帧长 98 B、CRC16=0xF062、RSSI -70 dBm、退避 1 s、输入约 850 token/输出约 570 token（示例单价折算 USD 0.000939）。

## 输入与约束锚点：深化：无线 OTA 升级、签名与回滚的假…（D05-deepen-085）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D05-deepen-085 |
| 主题焦点 | MCP 工具权限与数据外发：围绕「无线 OTA 升级、签名与回滚的假设清单与单变量实验：AI 辅助调试实战」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-085 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D05-deepen-085 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D05-deepen-085 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D05-deepen-085 |
| 验收指标 | 列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。· 记录 D05-deepen-085 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D05-deepen-085 |

## 协议字段与现象速查：深化：无线 OTA 升级、签名与回滚的假设清…（D05-deepen-085）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D05-deepen-085） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3330 示例：帧长 98 B、CRC16=0xF062、RSSI -70 dBm、退避 1 s、输入约 850 token/输出约 570 token（示例单价折算 USD 0.000939） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-085 的版本、链接与复查周期 |

## 本页事实清单（D05-deepen-085）

- **事实 1：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-deepen-085）
- **事实 2：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-deepen-085）
- **事实 3：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-deepen-085）
- **事实 4：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-deepen-085）
- **事实 5：** OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-deepen-085）
- **事实 6：** 每次只验证一个可证伪假设，假设写成「如果 X 则观察 Y 应变化为 Z」的形式。（D05-deepen-085）
- **事实 7：** 实验前先预测结果并记录，避免事后解释；预测错误也是重要证据。（D05-deepen-085）
- **事实 8：** 优先级按可能性×验证成本排序，先做 5 分钟内可完成的二分实验。（D05-deepen-085）
- **事实 9：** 连续两次实验不收敛就回到最小复现或补充观测，而不是继续猜。（D05-deepen-085）
- **事实 10：** 种子 3330 示例：帧长 98 B、CRC16=0xF062、RSSI -70 dBm、退避 1 s、输入约 850 token/输出约 570 token（示例单价折算 USD 0.000939）（D05-deepen-085）

## 工程场景与边界条件：深化：无线 OTA 升级、签名与回滚的假…（D05-deepen-085）

本页 D05-deepen-085 的讨论边界限定在无线 OTA 升级、签名与回滚：不做无关 refactor，只围绕假设清单与单变量实验收集可验证证据，种子 3330 示例：帧长 98 B、CRC16=0xF062、RSSI -70 dBm、退避 1 s、输入约 850 token/输出约 570 token（示例单价折算 USD 0.000939）。（记录 S3330-3619/1） 风险前置检查：OTA 分区大小小于新镜像或分区表未更新；同时避免 HTTPS 服务器证书/时间校验失败。两项都要写成失败注入或回归用例（补充：见「深化：无线 OTA 升级、签名与回滚的假设清单与单变量实验：AI 辅助调试实战——MCP 工具权限与数据外发」）。（记录 S3330-3619/2）

检查 D05-deepen-085 时不要漏掉：执行实验并记录预测 vs 实际；淘汰被证伪假设；把它对应到编号 S3330-3619 的命令输出。记录 D05-deepen-085 的关键前提：ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-deepen-085）；对应 S3330-3619 的证据文件。对 D05-deepen-085 而言，启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-deepen-085），这是后续判定与回归的依据（S3330-3619）。

另一条可核验信息：esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED（补充：见「深化：无线 OTA 升级、签名与回滚的假设清单与单变量实验：AI 辅助调试实战——MCP 工具权限与数据外发」）。（D05-deepen-085）；它决定无线 OTA 升级、签名与回滚的排错顺序与回退点（D05-deepen-085 / S3330-3619）（补充：见「深化：无线 OTA 升级、签名与回滚的假设清单与单变量实验：AI 辅助调试实战——MCP 工具权限与数据外发」）。从无线 OTA 升级、签名与回滚的观测点出发，每次只验证一个可证伪假设，假设写成「如果 X 则观察 Y 应变化为 Z」的形式。（D05-deepen-085）；D05-deepen-085 的复跑结果记入 S3330-3619。对 D05-deepen-085 的预算口径（S3330-3619）：输入 850 token、输出 570 token、折算 USD 0.000939；伴随 0xF062/98 B/-70 dBm/1 s 的复算参数。

事实依据来自 ESP-IDF OTA 升级文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…（补充：见「深化：无线 OTA 升级、签名与回滚的假设清单与单变量实验：AI 辅助调试实战——MCP 工具权限与数据外发」）。（记录 S3330-3619/3） 记录 D05-deepen-085 的下一步：按 `idf.py partition-table && idf.py partition-table-flash` 复跑并保存输出；若仍失败，把 OTA 分区大小小于新镜像或分区表未更新写成最小反例。（记录 S3330-3619/4）

围绕 D05-deepen-085，优先级按可能性×验证成本排序，先做 5 分钟内可完成的二分实验。（D05-deepen-085）；该条对应记录编号 S3330-3619。在无线 OTA 升级、签名与回滚任务里，种子 3330 示例：帧长 98 B、CRC16=0xF062、RSSI -70 dBm、退避 1 s、输入约 850 token/输出约 570 token（示例单价折算 USD 0.000939）（D05-deepen-085），随后用 D05-deepen-085/S3330-3619 的记录对照预期。对 D05-deepen-085 的验收而言，esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE；核对通过后登记 S3330-3619。编号 S3330-3619（D05-deepen-085）的算例条件：CRC16=0xF062，帧长 98 B，信号 -70 dBm，重试退避 1 s，预算 850+570 token（USD 0.000939）。

「深化：无线 OTA 升级、签名与回滚的假设清单与单变量实验：AI 辅助调试实战——MCP…」是 D05-deepen-085 的核心记录：对象无线 OTA 升级、签名与回滚，方法假设清单与单变量实验，所有数值均标注来源/测试条件，种子 3330 示例：帧长 98 B、CRC16=0xF062、RSSI -70 dBm、退避 1 s、输入约 850 token/输出约 570 token（示例单价折算 USD 0.000939）。（记录 S3330-3619/5） 本页 D05-deepen-085 的种子算例（S3330-3619）：帧长 98 B、CRC16=0xF062、RSSI -70 dBm、退避 1 s、输入约 850 token/输出约 570 token（USD 0.000939）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：无线 OTA 升级、签名与回滚的假设清单与单变量实验：AI 辅助调试实战——MCP 工具权限与数据外发」）。（记录 S3330-3619/6）

检查 D05-deepen-085 时不要漏掉：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查；把它对应到编号 S3330-3619 的命令输出。从风险控制角度，典型故障现象：写到 99% 重启后仍运行旧版本；在 D05-deepen-085 中把它写成失败注入或回归用例（S3330-3619）。围绕 D05-deepen-085，日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff；该条对应记录编号 S3330-3619。

## 关键结论与口径（8 条）（D05-deepen-085）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py partition-table && idf.py partition-table-flash` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-deepen-085：对象无线 OTA 升级、签名与回滚，方法假设清单与单变量实验，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 hypothesis-loop-ota-update-mcp-perm，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 3330 示例：帧长 98 B、CRC16=0xF062、RSSI -70 dBm、退避 1 s、输入约 850 token/输出约 570 token（示例单价折算 USD 0.000939）。
3. **事实参数与口径。** 参数与寄存器以 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 为准，写清单位、位宽与条件（如 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-deepen-085：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-deepen-085：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-deepen-085）：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-deepen-085）：OTA 分区大小小于新镜像或分区表未更新；次级风险 HTTPS 服务器证书/时间校验失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3330 示例：帧长 98 B、CRC16=0xF062、RSSI -70 dBm、退避 1 s、输入约 850 token/输出约 570 token（示例单价折算 USD 0.000939） 记录。边界记录（D05-deepen-085）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-deepen-085）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D05-deepen-085）

以下命令按无线 OTA 升级、签名与回滚与假设清单与单变量实验的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-085）（补充：见「深化：无线 OTA 升级、签名与回滚的假设清单与单变量实验：AI 辅助调试实战——MCP 工具权限与数据外发」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
idf.py -p /dev/ttyUSB0 monitor
# 假设清单与单变量实验 记录：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 3330 示例：帧长 98 B、CRC16=0xF062、RSSI -70 dBm、退避 1 s、输入约 850 token/输出约 570 token（示例单价折算 USD 0.000939）
sha256sum evidence_D05-deepen-085.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-085）

```text
# 观测点：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查
# 假设 1：OTA 分区大小小于新镜像或分区表未更新
# 假设 2：HTTPS 服务器证书/时间校验失败
# 预期日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff
# 注入/回退：断网 10 s → 采集证据 → 恢复环境
# 判定：从 N-1 升到 N 后重启运行新版本且版本号正确
# 方法要点：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。；为每个假设设计单变量实验与观测指标（日志/抓包/电流）。
```

## 检查维度对照（D05-deepen-085）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：无线 OTA 升级、签名与回滚的假设清单与单变…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：无线 OTA 升级、签名与回滚的假设清单与单变…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：无线 OTA 升级、签名与回滚的假设清单与单变…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：无线 OTA 升级、签名与回滚的假设清单与单变…」核对：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。| 是否满足「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-085） |
| 检查维度 5 | 「深化：无线 OTA 升级、签名与回滚的假设清单与单变…」核对：为每个假设设计单变量实验与观测指标（日志/抓包/电流）。| 是否满足「为每个假设设计单变量实验与观测指标（日志/抓包/电流）。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-085） |

## 资源与成本口径（D05-deepen-085）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 850 token / 输出约 570 token | 按示例单价折算 USD 0.000939；种子 3330 示例：帧长 98 B、CRC16=0xF062、RSSI -70 dBm、退避 1 s、输入约 850 token/输出约 570 token（示例单价折算 USD 0.000939） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -70 dBm，帧长 98 B，CRC16=0xF062 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-085 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-deepen-085）

- **误区 1：** 把「OTA 分区大小小于新镜像或分区表未更新」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-085）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-085）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D05-deepen-085）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D05-deepen-085）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 HTTPS 服务器证书/时间校验失败，必须保留失败输出与 diff（D05-deepen-085）。纠正：同时改多个变量导致无法归因；凭直觉直接改代码不记录假设（记录 D05-deepen-085）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3330 示例：帧长 98 B、CRC16=0xF062、RSSI -70 dBm、退避 1 s、输入约 850 token/输出约 570 token（示例单价折算 USD 0.000939） 仅作口径说明，上板需仪器与环境记录（D05-deepen-085）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D05-deepen-085）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-085）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-085）。

## 签字前检查（D05-deepen-085）

- [ ] 列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。（D05-deepen-085）
- [ ] 为每个假设设计单变量实验与观测指标（日志/抓包/电流）。（D05-deepen-085）
- [ ] 执行实验并记录预测 vs 实际；淘汰被证伪假设。（D05-deepen-085）
- [ ] 收敛到根因后补回归用例，并更新排查手册。（D05-deepen-085）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D05-deepen-085）
- [ ] 断网/断电注入后设备仍能回滚启动（D05-deepen-085）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-085）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D05-deepen-085）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-085）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-085）

## 相关页面（D05-deepen-085）

- 基础页：[r05-085-hypothesis-loop-ota-update.md](r05-085-hypothesis-loop-ota-update.md)
- 同模块关联：[r05-deepen-011-min-repro-ble-gatt-egress-offline.md](r05-deepen-011-min-repro-ble-gatt-egress-offline.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-deepen-085）

以下来源用于「深化：无线 OTA 升级、签名与回滚的假设清单与单变量实验：AI…」 口径核对（记录 D05-deepen-085），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-085）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-085）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-085）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-085）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-085）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-085）

---

**上一篇**：[面向OTA 升级的Git Bisect 二分定位全流程——抓包/串口命令审批与沙箱](./r05-deepen-084-git-bisect-ota-update-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[无线 OTA 升级、签名与回滚：调试上下文打包与脱敏排错手册——模型路由、上下文窗口与长日](./r05-deepen-086-context-pack-ota-update-routing-context.md)
