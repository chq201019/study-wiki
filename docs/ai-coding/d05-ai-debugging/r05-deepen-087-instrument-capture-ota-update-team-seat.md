---
title: "深化：抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕「抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-087-instrument-capture-ota-update.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收——团队席位、成本与退出迁移

「深化：抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-087）。本页按抓包与仪器协作取证组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「确定观测点与触发条件，固定信道/波特率/采样率（补充：见「深化：抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收——团队席位、成本与退出迁移」）。」，核验日期 2026-12-16；算例口径种子 3524 示例：帧长 52 B、CRC16=0x2884、RSSI -44 dBm、退避 16 s、输入约 1044 token/输出约 284 token（示例单价折算 USD 0.000654）。

## 场景锚点与输入事实：深化：抓包与仪器协作取证：无线 OTA…（D05-deepen-087）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D05-deepen-087 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕「抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收」补充无线 OTA 升级、签名与回滚的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-087 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D05-deepen-087 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D05-deepen-087 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D05-deepen-087 |
| 验收指标 | 确定观测点与触发条件，固定信道/波特率/采样率。· 记录 D05-deepen-087 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D05-deepen-087 |

## 故障现象与参数对照：深化：抓包与仪器协作取证：无线 OTA 升级…（D05-deepen-087）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D05-deepen-087） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3524 示例：帧长 52 B、CRC16=0x2884、RSSI -44 dBm、退避 16 s、输入约 1044 token/输出约 284 token（示例单价折算 USD 0.000654） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-087 的版本、链接与复查周期 |

## 本页事实清单（D05-deepen-087）

- **事实 1：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-deepen-087）
- **事实 2：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-deepen-087）
- **事实 3：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-deepen-087）
- **事实 4：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-deepen-087）
- **事实 5：** OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-deepen-087）
- **事实 6：** 抓包点覆盖空口、以太网/回环与串口三处，时间基准统一到同一主机或 NTP。（D05-deepen-087）
- **事实 7：** Wi-Fi 空口需 monitor mode 固定信道；BLE 用 sniffer 跟随连接；以太网用镜像口或 tcpdump -i any。（D05-deepen-087）
- **事实 8：** 逻辑分析仪用于 SPI/UART/I2C 时序与片选帧边界，示波器用于电源纹波与射频使能时序。（D05-deepen-087）
- **事实 9：** 抓包过滤器先宽后窄：先不过滤抓 100 包确认流量存在，再加 host/port/display filter。（D05-deepen-087）
- **事实 10：** 种子 3524 示例：帧长 52 B、CRC16=0x2884、RSSI -44 dBm、退避 16 s、输入约 1044 token/输出约 284 token（示例单价折算 USD 0.000654）（D05-deepen-087）

## 工程场景与边界条件：深化：抓包与仪器协作取证：无线 OTA…（D05-deepen-087）

本页 D05-deepen-087 的讨论边界限定在无线 OTA 升级、签名与回滚：不做无关 refactor，只围绕抓包与仪器协作取证收集可验证证据，种子 3524 示例：帧长 52 B、CRC16=0x2884、RSSI -44 dBm、退避 16 s、输入约 1044 token/输出约 284 token（示例单价折算 USD 0.000654）。（记录 S3524-0957/1） 关键参数包括 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，寄存器/协议字段涉及 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S3524-0957/2）

复核 D05-deepen-087 时逐字确认：确定观测点与触发条件，固定信道/波特率/采样率（S3524-0957）。检查 D05-deepen-087 时不要漏掉：用 tshark/逻辑分析仪解码，导出关键字段与时间线；把它对应到编号 S3524-0957 的命令输出。将 ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-deepen-087） 列为 D05-deepen-087 的必填证据（编号 S3524-0957）。

在执行记录中补充：ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-deepen-087），并由 D05-deepen-087 的验收清单核对（S3524-0957）。另一条可核验信息：esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED（补充：见「深化：抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收——团队席位、成本与退出迁移」）。（D05-deepen-087）；它决定无线 OTA 升级、签名与回滚的排错顺序与回退点（D05-deepen-087 / S3524-0957）（补充：见「深化：抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收——团队席位、成本与退出迁移」）。示例值核对行（D05-deepen-087 / S3524-0957）：52 B、CRC16=0x2884、-44 dBm、退避 16 s、token 1044/284、费用 USD 0.000654（补充：见「深化：抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收——团队席位、成本与退出迁移」）。

每条结论都对应 ESP-IDF OTA 升级文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D05-deepen-087）（补充：见「深化：抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收——团队席位、成本与退出迁移」）。（记录 S3524-0957/3） 记录 D05-deepen-087 的下一步：按 `idf.py partition-table && idf.py partition-table-flash` 复跑并保存输出；若仍失败，把 OTA 分区大小小于新镜像或分区表未更新写成最小反例。（记录 S3524-0957/4）

围绕 D05-deepen-087，抓包点覆盖空口、以太网/回环与串口三处，时间基准统一到同一主机或 NTP。（D05-deepen-087）；该条对应记录编号 S3524-0957。面向无线 OTA 升级、签名与回滚，逻辑分析仪用于 SPI/UART/I2C 时序与片选帧边界，示波器用于电源纹波与射频使能时序。（D05-deepen-087）；若偏差超阈值，按 D05-deepen-087 的步骤回退（S3524-0957）。将种子 3524 示例：帧长 52 B、CRC16=0x2884、RSSI -44 dBm、退避 16 s、输入约 1044 token/输出约 284 token（示例单价折算 USD 0.000654）（D05-deepen-087） 列为 D05-deepen-087 的必填证据（编号 S3524-0957）。示例值核对行（D05-deepen-087 / S3524-0957）：52 B、CRC16=0x2884、-44 dBm、退避 16 s、token 1044/284、费用 USD 0.000654（补充：见「深化：抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收——团队席位、成本与退出迁移」）。

D05-deepen-087 把「深化：抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收——团队席位、成本与退出迁移」当作可验证工程：对象无线 OTA 升级、签名与回滚，方法抓包与仪器协作取证，预算口径种子 3524 示例：帧长 52 B、CRC16=0x2884、RSSI -44 dBm、退避 16 s、输入约 1044 token/输出约 284 token（示例单价折算 USD 0.000654）。（记录 S3524-0957/5） 对 D05-deepen-087 的预算口径（S3524-0957）：输入 1044 token、输出 284 token、折算 USD 0.000654；伴随 0x2884/52 B/-44 dBm/16 s 的复算参数。遗留项须写清影响范围、临时绕过方式与到期复查日；D05-deepen-087 记录不得只留结论。（记录 S3524-0957/6）

对 D05-deepen-087 而言，esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE，这是后续判定与回归的依据（S3524-0957）。面向无线 OTA 升级、签名与回滚的交叉验证：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查，与 S3524-0957 对应的日志/抓包时间窗一并归档（D05-deepen-087）。复核清单第 D05-deepen-087 项：典型故障现象：写到 99% 重启后仍运行旧版本（编号 S3524-0957）。

## 关键结论与口径（8 条）（D05-deepen-087）

1. **范围与完成定义。** 「深化：抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收——团队席位、成本与退出迁移」的第一约束是边界：对象无线 OTA 升级、签名与回滚，方法抓包与仪器协作取证，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-deepen-087：对象无线 OTA 升级、签名与回滚，方法抓包与仪器协作取证，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF OTA 升级文档，噪声日志先裁剪并保留行号。本页输入标识 instrument-capture-ota-update-team-seat，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 3524 示例：帧长 52 B、CRC16=0x2884、RSSI -44 dBm、退避 16 s、输入约 1044 token/输出约 284 token（示例单价折算 USD 0.000654）。
3. **事实参数与口径。** 参数与寄存器以 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 为准，写清单位、位宽与条件（如 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-deepen-087：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py partition-table && idf.py partition-table-flash` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-deepen-087：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖确定观测点与触发条件，固定信道/波特率/采样率。与异常路径；保留 `idf.py partition-table && idf.py partition-table-flash` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-deepen-087）：确定观测点与触发条件，固定信道/波特率/采样率。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-deepen-087）：OTA 分区大小小于新镜像或分区表未更新；次级风险 HTTPS 服务器证书/时间校验失败。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-deepen-087）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-deepen-087）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D05-deepen-087）

以下命令按无线 OTA 升级、签名与回滚与抓包与仪器协作取证的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-087）（补充：见「深化：抓包与仪器协作取证：无线 OTA 升级、签名与回滚场景的操作与验收——团队席位、成本与退出迁移」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
idf.py -p /dev/ttyUSB0 monitor
# 抓包与仪器协作取证 记录：确定观测点与触发条件，固定信道/波特率/采样率。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 3524 示例：帧长 52 B、CRC16=0x2884、RSSI -44 dBm、退避 16 s、输入约 1044 token/输出约 284 token（示例单价折算 USD 0.000654）
sha256sum evidence_D05-deepen-087.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-087）

```text
# 观测点：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查
# 假设 1：OTA 分区大小小于新镜像或分区表未更新
# 假设 2：HTTPS 服务器证书/时间校验失败
# 预期日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff
# 注入/回退：断网 10 s → 采集证据 → 恢复环境
# 判定：从 N-1 升到 N 后重启运行新版本且版本号正确
# 方法要点：确定观测点与触发条件，固定信道/波特率/采样率。；先验证抓包可见性，再执行故障激励并保存原始文件。
```

## 判定矩阵与证据（D05-deepen-087）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：抓包与仪器协作取证：无线 OTA 升级…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：抓包与仪器协作取证：无线 OTA 升级…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：抓包与仪器协作取证：无线 OTA 升级…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：抓包与仪器协作取证：无线 OTA 升级…」核对：确定观测点与触发条件，固定信道/波特率/采样率。| 是否满足「确定观测点与触发条件，固定信道/波特率/采样率。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-087） |
| 检查维度 5 | 「深化：抓包与仪器协作取证：无线 OTA 升级…」核对：先验证抓包可见性，再执行故障激励并保存原始文件。| 是否满足「先验证抓包可见性，再执行故障激励并保存原始文件。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-deepen-087） |

## token/重试预算表（D05-deepen-087）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1044 token / 输出约 284 token | 按示例单价折算 USD 0.000654；种子 3524 示例：帧长 52 B、CRC16=0x2884、RSSI -44 dBm、退避 16 s、输入约 1044 token/输出约 284 token（示例单价折算 USD 0.000654） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -44 dBm，帧长 52 B，CRC16=0x2884 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-087 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D05-deepen-087）

- **误区 1：** 把「OTA 分区大小小于新镜像或分区表未更新」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-087）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-087）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D05-deepen-087）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D05-deepen-087）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 HTTPS 服务器证书/时间校验失败，必须保留失败输出与 diff（D05-deepen-087）。纠正：抓包未开 monitor/选错接口；示波器地线过长引入噪声；大文件未裁剪导致无法复查（记录 D05-deepen-087）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3524 示例：帧长 52 B、CRC16=0x2884、RSSI -44 dBm、退避 16 s、输入约 1044 token/输出约 284 token（示例单价折算 USD 0.000654） 仅作口径说明，上板需仪器与环境记录（D05-deepen-087）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D05-deepen-087）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-087）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-deepen-087）。

## 放行检查（D05-deepen-087）

- [ ] 确定观测点与触发条件，固定信道/波特率/采样率。（D05-deepen-087）
- [ ] 先验证抓包可见性，再执行故障激励并保存原始文件。（D05-deepen-087）
- [ ] 用 tshark/逻辑分析仪解码，导出关键字段与时间线。（D05-deepen-087）
- [ ] 证据与日志对齐，标注时间偏差与丢包/截断情况。（D05-deepen-087）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D05-deepen-087）
- [ ] 断网/断电注入后设备仍能回滚启动（D05-deepen-087）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-087）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D05-deepen-087）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-087）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-087）

## 关联阅读（D05-deepen-087）

- 基础页：[r05-087-instrument-capture-ota-update.md](r05-087-instrument-capture-ota-update.md)
- 同模块关联：[r05-deepen-017-instrument-capture-ble-gatt-upgrade-regression.md](r05-deepen-017-instrument-capture-ble-gatt-upgrade-regression.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-deepen-087）

以下来源用于「深化：抓包与仪器协作取证：无线 OTA 升级…」 口径核对（记录 D05-deepen-087），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-087）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-087）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-087）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-087）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-087）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-087）

---

**上一篇**：[无线 OTA 升级、签名与回滚：调试上下文打包与脱敏排错手册——模型路由、上下文窗口与长日](./r05-deepen-086-context-pack-ota-update-routing-context.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试——无线 OTA 升级、签名与回滚×故障注入与边界复现——审计证据、合规与许](./r05-deepen-088-fault-inject-ota-update-audit-license.md)
