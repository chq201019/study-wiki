---
title: "深化：AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现——审计证据、合规与许可"
description: "审计证据、合规与许可：围绕「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-088-fault-inject-ota-update.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现——审计证据、合规与许可

「深化：AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现——审计证据、合规与许可」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-088）。本页按故障注入与边界复现组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「定义注入矩阵：故障类型 × 强度 × 注入时刻（补充：见「深化：AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现——审计证据、合规与许可」）。」，核验日期 2026-12-16；算例口径种子 3621 示例：帧长 29 B、CRC16=0x4495、RSSI -86 dBm、退避 2 s、输入约 1141 token/输出约 381 token（示例单价折算 USD 0.000799）。

## 输入与约束锚点：深化：AI 辅助调试——无线 OTA…（D05-deepen-088）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D05-deepen-088 |
| 主题焦点 | 审计证据、合规与许可：围绕「AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-088 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D05-deepen-088 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D05-deepen-088 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D05-deepen-088 |
| 验收指标 | 定义注入矩阵：故障类型 × 强度 × 注入时刻。· 记录 D05-deepen-088 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D05-deepen-088 |

## 关键字段与命令速查表：深化：AI 辅助调试——无线 OTA 升级…（D05-deepen-088）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D05-deepen-088） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3621 示例：帧长 29 B、CRC16=0x4495、RSSI -86 dBm、退避 2 s、输入约 1141 token/输出约 381 token（示例单价折算 USD 0.000799） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-088 的版本、链接与复查周期 |

## 可核验事实清单（D05-deepen-088）

- **事实 1：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-deepen-088）
- **事实 2：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-deepen-088）
- **事实 3：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-deepen-088）
- **事实 4：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-deepen-088）
- **事实 5：** OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-deepen-088）
- **事实 6：** 故障注入清单涵盖断网、丢包、延迟、抖动、重复、乱序、断电、弱信号、错误凭据与服务器 5xx。（D05-deepen-088）
- **事实 7：** Linux 用 tc netem 注入弱网，嵌入式用可编程衰减器/屏蔽箱或软件丢包开关。（D05-deepen-088）
- **事实 8：** 注入强度按阶梯递增（丢包 1%→5%→10%），记录首次失效阈值而非只测极限。（D05-deepen-088）
- **事实 9：** 每次注入必须可一键恢复（tc qdisc del dev eth0 root），并确认恢复后功能自愈。（D05-deepen-088）
- **事实 10：** 种子 3621 示例：帧长 29 B、CRC16=0x4495、RSSI -86 dBm、退避 2 s、输入约 1141 token/输出约 381 token（示例单价折算 USD 0.000799）（D05-deepen-088）

## 对象拆解与边界：深化：AI 辅助调试——无线 OTA…（D05-deepen-088）

「深化：AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现——审计证据、合规与许可」是 D05-deepen-088 的核心记录：对象无线 OTA 升级、签名与回滚，方法故障注入与边界复现，所有数值均标注来源/测试条件，种子 3621 示例：帧长 29 B、CRC16=0x4495、RSSI -86 dBm、退避 2 s、输入约 1141 token/输出约 381 token（示例单价折算 USD 0.000799）。（记录 S3621-2199/1） 事实依据来自 ESP-IDF OTA 升级文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…。（记录 S3621-2199/2）

检查 D05-deepen-088 时不要漏掉：种子 3621 示例：帧长 29 B、CRC16=0x4495、RSSI -86 dBm、退避 2 s、输入约 1141 token/输出约 381 token（示例单价折算 USD 0.000799）（D05-deepen-088）；把它对应到编号 S3621-2199 的命令输出。复核 D05-deepen-088 时逐字确认：esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE（S3621-2199）。记录 D05-deepen-088 的关键前提：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查；对应 S3621-2199 的证据文件。

结合无线 OTA 升级、签名与回滚的现场条件，典型故障现象：OTA 返回 HTTP 404/证书错误；在 D05-deepen-088 中以 `idf.py partition-table && idf.py partition-table-flash` 复验并登记 S3621-2199。结合故障注入与边界复现，典型故障现象：新固件启动崩溃后被回滚；若与预期不符，按 S3621-2199 回到原始证据定位（D05-deepen-088）。记录 D05-deepen-088/S3621-2199 的示例参数：29 B 帧、0x4495 校验、-86 dBm、2 s 退避、1141/381 token（USD 0.000799）。

风险前置检查：OTA 分区大小小于新镜像或分区表未更新；同时避免 HTTPS 服务器证书/时间校验失败（补充：见「深化：AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现——审计证据、合规与许可」）。两项都要写成失败注入或回归用例（补充：见「深化：AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现——审计证据、合规与许可」）。（记录 S3621-2199/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D05-deepen-088 记录不得只留结论。（记录 S3621-2199/4）

在 D05-deepen-088 的证据表中补一行：日志样例：E (5100) esp_https_ota: Server certificate validation failed（编号 S3621-2199）。针对故障注入与边界复现的落地：OTA 分区大小小于新镜像或分区表未更新；把 D05-deepen-088 的判定结果写入 S3621-2199。检查 D05-deepen-088 时不要漏掉：写入后未调用 esp_ota_set_boot_partition 或未确认有效；把它对应到编号 S3621-2199 的命令输出。本页 S3621-2199 复算样例：0x4495（CRC16）、29 B 载荷、-86 dBm、2 s、1141/381 token、USD 0.000799，记录于 D05-deepen-088。

D05-deepen-088 记录的对象为无线 OTA 升级、签名与回滚，主验证命令 `idf.py partition-table && idf.py partition-table-flash`；本文用故障注入与边界复现组织事实、操作与反例，种子 3621 示例：帧长 29 B、CRC16=0x4495、RSSI -86 dBm、退避 2 s、输入约 1141 token/输出约 381 token（示例单价折算 USD 0.000799）。（记录 S3621-2199/5） 记录 D05-deepen-088/S3621-2199 的示例参数：29 B 帧、0x4495 校验、-86 dBm、2 s 退避、1141/381 token（USD 0.000799）。完成后把本页 D05-deepen-088 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S3621-2199/6）

现场记录要点：定义注入矩阵：故障类型 × 强度 × 注入时刻；填写时附上 D05-deepen-088 与编号 S3621-2199。面向无线 OTA 升级、签名与回滚，定位失效阈值与错误处理路径，验证超时/重试/回滚；若偏差超阈值，按 D05-deepen-088 的步骤回退（S3621-2199）。把以下内容写入 D05-deepen-088 的复现记录：ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-deepen-088）（S3621-2199）。

## 落地步骤要点（8 条）（D05-deepen-088）

1. **范围与完成定义。** 「深化：AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现——审计证据、合规与许可」的第一约束是边界：对象无线 OTA 升级、签名与回滚，方法故障注入与边界复现，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-deepen-088：对象无线 OTA 升级、签名与回滚，方法故障注入与边界复现，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF OTA 升级文档，噪声日志先裁剪并保留行号。本页输入标识 fault-inject-ota-update-audit-license，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 3621 示例：帧长 29 B、CRC16=0x4495、RSSI -86 dBm、退避 2 s、输入约 1141 token/输出约 381 token（示例单价折算 USD 0.000799）。
3. **事实参数与口径。** 参数与寄存器以 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 为准，写清单位、位宽与条件（如 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-deepen-088：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-deepen-088：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-deepen-088）：定义注入矩阵：故障类型 × 强度 × 注入时刻。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：OTA 分区大小小于新镜像或分区表未更新；次级风险：HTTPS 服务器证书/时间校验失败。两者都应写成反例/失败注入并加入回归集。反例记录（D05-deepen-088）：OTA 分区大小小于新镜像或分区表未更新；次级风险 HTTPS 服务器证书/时间校验失败。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-deepen-088）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py partition-table && idf.py partition-table-flash` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-deepen-088）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 可执行示例与模板（D05-deepen-088）

以下命令按无线 OTA 升级、签名与回滚与故障注入与边界复现的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-088）（补充：见「深化：AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现——审计证据、合规与许可」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
idf.py -p /dev/ttyUSB0 monitor
# 故障注入与边界复现 记录：定义注入矩阵：故障类型 × 强度 × 注入时刻。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 3621 示例：帧长 29 B、CRC16=0x4495、RSSI -86 dBm、退避 2 s、输入约 1141 token/输出约 381 token（示例单价折算 USD 0.000799）
sha256sum evidence_D05-deepen-088.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-088）

```text
# 观测点：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查
# 假设 1：OTA 分区大小小于新镜像或分区表未更新
# 假设 2：HTTPS 服务器证书/时间校验失败
# 预期日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff
# 注入/回退：断网 10 s → 采集证据 → 恢复环境
# 判定：从 N-1 升到 N 后重启运行新版本且版本号正确
# 方法要点：定义注入矩阵：故障类型 × 强度 × 注入时刻。；记录基线指标后逐项注入并保存日志/抓包。
```

## 检查维度对照（D05-deepen-088）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：AI 辅助调试——无线 OTA 升级…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：AI 辅助调试——无线 OTA 升级…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：AI 辅助调试——无线 OTA 升级…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：AI 辅助调试——无线 OTA 升级…」核对：定义注入矩阵：故障类型 × 强度 × 注入时刻。| 是否满足「定义注入矩阵：故障类型 × 强度 × 注入时刻。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-088） |
| 检查维度 5 | 「深化：AI 辅助调试——无线 OTA 升级…」核对：记录基线指标后逐项注入并保存日志/抓包。| 是否满足「记录基线指标后逐项注入并保存日志/抓包。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-088） |

## token/重试预算表（D05-deepen-088）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1141 token / 输出约 381 token | 按示例单价折算 USD 0.000799；种子 3621 示例：帧长 29 B、CRC16=0x4495、RSSI -86 dBm、退避 2 s、输入约 1141 token/输出约 381 token（示例单价折算 USD 0.000799） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -86 dBm，帧长 29 B，CRC16=0x4495 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-088 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D05-deepen-088）

- **误区 1：** 把「OTA 分区大小小于新镜像或分区表未更新」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-088）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-088）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D05-deepen-088）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D05-deepen-088）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 HTTPS 服务器证书/时间校验失败，必须保留失败输出与 diff（D05-deepen-088）。纠正：注入后未清理 qdisc/路由导致后续结果全部污染；只测单一故障不测叠加（记录 D05-deepen-088）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3621 示例：帧长 29 B、CRC16=0x4495、RSSI -86 dBm、退避 2 s、输入约 1141 token/输出约 381 token（示例单价折算 USD 0.000799） 仅作口径说明，上板需仪器与环境记录（D05-deepen-088）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D05-deepen-088）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-088）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-088）。

## 验收核对表（D05-deepen-088）

- [ ] 定义注入矩阵：故障类型 × 强度 × 注入时刻。（D05-deepen-088）
- [ ] 记录基线指标后逐项注入并保存日志/抓包。（D05-deepen-088）
- [ ] 定位失效阈值与错误处理路径，验证超时/重试/回滚。（D05-deepen-088）
- [ ] 修复后重复注入矩阵，确保全部通过并更新清单。（D05-deepen-088）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D05-deepen-088）
- [ ] 断网/断电注入后设备仍能回滚启动（D05-deepen-088）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-088）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D05-deepen-088）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-088）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-088）

## 关联阅读（D05-deepen-088）

- 基础页：[r05-088-fault-inject-ota-update.md](r05-088-fault-inject-ota-update.md)
- 同模块关联：[r05-deepen-020-fix-regression-ble-gatt-weaknet-stress.md](r05-deepen-020-fix-regression-ble-gatt-weaknet-stress.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-deepen-088）

以下来源用于「深化：AI 辅助调试——无线 OTA 升级…」 口径核对（记录 D05-deepen-088），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现——审计证据、合规与许可」）。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-088）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-088）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-088）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-088）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-088）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-088）

---

**上一篇**：[抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收——团队席位、成本与退出](./r05-deepen-087-instrument-capture-ota-update-team-seat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[无线 OTA 升级、签名与回滚寄存器/配置差异对比：证据、命令与回归——版本升级回归](./r05-deepen-089-register-diff-ota-update-upgrade-regression.md)
