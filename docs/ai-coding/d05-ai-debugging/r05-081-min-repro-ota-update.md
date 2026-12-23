---
title: "最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收"
description: "无线 OTA 升级、签名与回滚场景下的最小可复现构建：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收

「最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-081）。本页按最小可复现构建组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志（补充：见「最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收」）。」，核验日期 2026-12-16；算例口径种子 2929 示例：帧长 57 B、CRC16=0x5221、RSSI -54 dBm、退避 16 s、输入约 449 token/输出约 169 token（示例单价折算 USD 0.000337）。

## 场景事实卡：最小可复现构建：无线 OTA 升级…（D05-new-081）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D05-new-081 |
| 主题焦点 | 无线 OTA 升级、签名与回滚场景下的最小可复现构建：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-081 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D05-new-081 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D05-new-081 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D05-new-081 |
| 验收指标 | 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。· 记录 D05-new-081 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D05-new-081 |

## 协议参数与错误码速查：最小可复现构建：无线 OTA 升级…（D05-new-081）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D05-new-081） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2929 示例：帧长 57 B、CRC16=0x5221、RSSI -54 dBm、退避 16 s、输入约 449 token/输出约 169 token（示例单价折算 USD 0.000337） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-081 的版本、链接与复查周期 |

## 10 条具体事实（D05-new-081）

- **事实 1：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-new-081）
- **事实 2：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D05-new-081）
- **事实 3：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-new-081）
- **事实 4：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D05-new-081）
- **事实 5：** OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-new-081）
- **事实 6：** 最小复现应同时固定硬件版本、固件 commit、SDK 版本、配置项、网络环境与输入数据五要素。（D05-new-081）
- **事实 7：** 把复现步骤压缩成单条可执行命令或脚本，任何人工前置步骤都会降低复现率。（D05-new-081）
- **事实 8：** 一次只保留一个变量（信道/SSID/断网时间/负载），去掉与故障无关的业务逻辑。（D05-new-081）
- **事实 9：** 记录复现率（如 10 次中 7 次）比「有时出现」更可验收，目标 ≥80%。（D05-new-081）
- **事实 10：** 种子 2929 示例：帧长 57 B、CRC16=0x5221、RSSI -54 dBm、退避 16 s、输入约 449 token/输出约 169 token（示例单价折算 USD 0.000337）（D05-new-081）

## 对象拆解与边界：最小可复现构建：无线 OTA 升级…（D05-new-081）

本页 D05-new-081 的讨论边界限定在无线 OTA 升级、签名与回滚：不做无关 refactor，只围绕最小可复现构建收集可验证证据，种子 2929 示例：帧长 57 B、CRC16=0x5221、RSSI -54 dBm、退避 16 s、输入约 449 token/输出约 169 token（示例单价折算 USD 0.000337）。（记录 S2929-2917/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S2929-2917/2）

具体到 D05-new-081：日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff。复核清单第 D05-new-081 项：日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB（编号 S2929-2917）。现场核对项（D05-new-081）：HTTPS 服务器证书/时间校验失败，同时保留 S2929-2917 的原始输出。

执行最小可复现构建时注意：写入后未调用 esp_ota_set_boot_partition 或未确认有效；最终由 D05-new-081 的清单核验（S2929-2917）。面向无线 OTA 升级、签名与回滚的交叉验证：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志，与 S2929-2917 对应的日志/抓包时间窗一并归档（D05-new-081）。示例值核对行（D05-new-081 / S2929-2917）：57 B、CRC16=0x5221、-54 dBm、退避 16 s、token 449/169、费用 USD 0.000337。

若日志或抓包与预期不符，先复核 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 与版本信息，再调整假设（D05-new-081）（补充：见「最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收」）。（记录 S2929-2917/3） 记录 D05-new-081 的下一步：按 `idf.py partition-table && idf.py partition-table-flash` 复跑并保存输出；若仍失败，把 OTA 分区大小小于新镜像或分区表未更新写成最小反例。（记录 S2929-2917/4）

工作底稿里应保留这一条：连续运行 ≥10 次统计复现率，低于 80% 时继续收敛变量（D05-new-081 / S2929-2917）。从风险控制角度，ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D05-new-081）；在 D05-new-081 中把它写成失败注入或回归用例（S2929-2917）。围绕 D05-new-081，启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D05-new-081）；该条对应记录编号 S2929-2917。记录 D05-new-081/S2929-2917 的示例参数：57 B 帧、0x5221 校验、-54 dBm、16 s 退避、449/169 token（USD 0.000337）。

D05-new-081 把「最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收」当作可验证工程：对象无线 OTA 升级、签名与回滚，方法最小可复现构建，预算口径种子 2929 示例：帧长 57 B、CRC16=0x5221、RSSI -54 dBm、退避 16 s、输入约 449 token/输出约 169 token（示例单价折算 USD 0.000337）。（记录 S2929-2917/5） 本页 S2929-2917 复算样例：0x5221（CRC16）、57 B 载荷、-54 dBm、16 s、449/169 token、USD 0.000337，记录于 D05-new-081。最终交付包含：证据包、命令记录、种子 2929 示例：帧长 57 B、CRC16=0x5221、RSSI -54 dBm、退避 16 s、输入约 449 token/输出约 169 token（示例单价折算 USD 0.000337） 的预算说明、风险清单与验收签字。（记录 S2929-2917/6）

记录 D05-new-081 的关键前提：OTA 前应通过 esp_ota_get_next_update_partition 获取非活动分区，并确认分区大小 ≥ 新镜像大小。（D05-new-081）；对应 S2929-2917 的证据文件。把上述事实落到无线 OTA 升级、签名与回滚场景：把复现步骤压缩成单条可执行命令或脚本，任何人工前置步骤都会降低复现率。（D05-new-081），最终以 `idf.py partition-table && idf.py partition-table-flash` 输出复核（D05-new-081 / S2929-2917）。工作底稿里应保留这一条：记录复现率（如 10 次中 7 次）比「有时出现」更可验收，目标 ≥80%。（D05-new-081）（D05-new-081 / S2929-2917）。

## 落地步骤要点（8 条）（D05-new-081）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py partition-table && idf.py partition-table-flash` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-new-081：对象无线 OTA 升级、签名与回滚，方法最小可复现构建，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF OTA 升级文档，噪声日志先裁剪并保留行号。本页输入标识 min-repro-ota-update，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 2929 示例：帧长 57 B、CRC16=0x5221、RSSI -54 dBm、退避 16 s、输入约 449 token/输出约 169 token（示例单价折算 USD 0.000337）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF OTA 升级文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-new-081：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-new-081：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-new-081）：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-new-081）：OTA 分区大小小于新镜像或分区表未更新；次级风险 HTTPS 服务器证书/时间校验失败。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 2929 示例：帧长 57 B、CRC16=0x5221、RSSI -54 dBm、退避 16 s、输入约 449 token/输出约 169 token（示例单价折算 USD 0.000337） 记录。边界记录（D05-new-081）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-081）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-new-081）

以下命令按无线 OTA 升级、签名与回滚与最小可复现构建的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-081）（补充：见「最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
idf.py -p /dev/ttyUSB0 monitor
# 最小可复现构建 记录：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 2929 示例：帧长 57 B、CRC16=0x5221、RSSI -54 dBm、退避 16 s、输入约 449 token/输出约 169 token（示例单价折算 USD 0.000337）
sha256sum evidence_D05-new-081.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-081）

```text
# 观测点：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查
# 假设 1：OTA 分区大小小于新镜像或分区表未更新
# 假设 2：HTTPS 服务器证书/时间校验失败
# 预期日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff
# 注入/回退：断网 10 s → 采集证据 → 恢复环境
# 判定：从 N-1 升到 N 后重启运行新版本且版本号正确
# 方法要点：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。
```

## 风险与证据矩阵（D05-new-081）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「最小可复现构建：无线 OTA 升级…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「最小可复现构建：无线 OTA 升级…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「最小可复现构建：无线 OTA 升级…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「最小可复现构建：无线 OTA 升级…」核对：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。| 是否满足「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-new-081） |
| 检查维度 5 | 「最小可复现构建：无线 OTA 升级…」核对：写 run.sh：烧录指定 commit → 按固定顺序上电 →… | 是否满足「写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 →… | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D05-new-081） |

## 时间窗口与预算（D05-new-081）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 449 token / 输出约 169 token | 按示例单价折算 USD 0.000337；种子 2929 示例：帧长 57 B、CRC16=0x5221、RSSI -54 dBm、退避 16 s、输入约 449 token/输出约 169 token（示例单价折算 USD 0.000337） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -54 dBm，帧长 57 B，CRC16=0x5221 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-081 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-new-081）

- **误区 1：** 把「OTA 分区大小小于新镜像或分区表未更新」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-081）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-new-081）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D05-new-081）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D05-new-081）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 HTTPS 服务器证书/时间校验失败，必须保留失败输出与 diff（D05-new-081）。纠正：复现依赖手工步骤或特定手机/路由器环境，换人即失效（记录 D05-new-081）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2929 示例：帧长 57 B、CRC16=0x5221、RSSI -54 dBm、退避 16 s、输入约 449 token/输出约 169 token（示例单价折算 USD 0.000337） 仅作口径说明，上板需仪器与环境记录（D05-new-081）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D05-new-081）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-081）。纠正：HTTPS 服务器证书/时间校验失败（记录 D05-new-081）。

## 验收核对表（D05-new-081）

- [ ] 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。（D05-new-081）
- [ ] 写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。（D05-new-081）
- [ ] 连续运行 ≥10 次统计复现率，低于 80% 时继续收敛变量。（D05-new-081）
- [ ] 把最小复现目录、hex/elf 校验和与网络拓扑图归档到证据目录。（D05-new-081）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D05-new-081）
- [ ] 断网/断电注入后设备仍能回滚启动（D05-new-081）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-081）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D05-new-081）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-081）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-081）

## 关联阅读（D05-new-081）

- 配套深化页：[r05-deepen-081-min-repro-ota-update-automation.md](r05-deepen-081-min-repro-ota-update-automation.md)
- 同模块关联：[r05-095-hypothesis-loop-at-uart.md](r05-095-hypothesis-loop-at-uart.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-new-081）

以下来源用于「最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收」 口径核对（记录 D05-new-081），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-081）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-081）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-081）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-081）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-081）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-081）

---

**上一篇**：[以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册](./r05-080-fix-regression-eth-phy.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试——无线 OTA 升级、签名与回滚×日志分级与断点调试](./r05-082-logs-breakpoints-ota-update.md)
