---
title: "R05 专题：网络配置外置与校验（OTA 升级）"
description: "把 SSID/端口/超时/重试等硬编码常量外置到 Kconfig/NVS/配置文件并校验；结合 无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader /…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r05", "AI 辅助重构与迁移", "新写", "ota-update", "topic/ota"]
category: AI 辅助开发
round: R05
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

# R05 专题：网络配置外置与校验（OTA 升级）

「R05 专题：网络配置外置与校验（OTA 升级）」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D08-new-009）。 本页按 网络配置外置与校验 组织：验收命令为 `idf.py menuconfig`，通过标准为「坏配置被拒绝并保留旧有效值」，核验日期 2026-12-16；算例口径 种子 8945 示例：帧长 73 B、CRC16=0x11A1、RSSI -75 dBm、退避 1 s、输入约 865 token/输出约 425 token（示例单价折算 USD 0.000769）。

## 场景事实卡：R05 专题：网络配置外置与校验（OTA…（D08-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D08-new-009 |
| 主题焦点 | 把 SSID/端口/超时/重试等硬编码常量外置到 Kconfig/NVS/配置文件并校验；结合 无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双… · 记录 D08-new-009 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D08-new-009 |
| 寄存器/环境/约束 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… · 记录 D08-new-009 |
| 主验证命令 | `idf.py menuconfig` · 记录 D08-new-009 |
| 验收指标 | 坏配置被拒绝并保留旧有效值 · 记录 D08-new-009 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D08-new-009 |

## 故障现象与参数对照：R05 专题：网络配置外置与校验（OTA…（D08-new-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D08-new-009） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8945 示例：帧长 73 B、CRC16=0x11A1、RSSI -75 dBm、退避 1 s、输入约 865 token/输出约 425 token（示例单价折算 USD 0.000769） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D08-new-009 的版本、链接与复查周期 |

## 10 条具体事实（D08-new-009）

- **事实 1：** 区分编译期默认值（Kconfig）与运行期可写配置（NVS），敏感项加密存储。（D08-new-009）
- **事实 2：** 配置加载时做范围/格式校验（端口 1–65535、超时 >0、SSID ≤32 字节、URL 以 https:// 开头）。（D08-new-009）
- **事实 3：** 提供配置版本号与迁移逻辑，旧配置缺失字段用默认值。（D08-new-009）
- **事实 4：** 配置变更后生效方式明确（重启或热更新），并记录日志（脱敏）。（D08-new-009）
- **事实 5：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D08-new-009）
- **事实 6：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end() 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D08-new-009）
- **事实 7：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback() 才算确认，否则重启回滚。（D08-new-009）
- **事实 8：** esp_ota_get_state_partition() 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D08-new-009）
- **事实 9：** 把 SSID/端口/超时/重试等硬编码常量外置到 Kconfig/NVS/配置文件并校验：本页采用 无线 OTA 升级、签名与回滚 作为落地对象，示例值均标注条件（D08-new-009）
- **事实 10：** 种子 8945 示例：帧长 73 B、CRC16=0x11A1、RSSI -75 dBm、退避 1 s、输入约 865 token/输出约 425 token（示例单价折算 USD 0.000769）（D08-new-009）

## 场景拆解与适用边界：R05 专题：网络配置外置与校验（OTA…（D08-new-009）

D08-new-009 记录的对象为 无线 OTA 升级、签名与回滚，主验证命令 `idf.py menuconfig`；本文用 网络配置外置与校验 组织事实、操作与反例，种子 8945 示例：帧长 73 B、CRC16=0x11A1、RSSI -75 dBm、退避 1 s、输入约 865 token/输出约 425 token（示例单价折算 USD 0.000769）（补充：见「R05 专题：网络配置外置与校验（OTA 升级）」）。（记录 S8945-2123/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S8945-2123/2）

将 配置加载时做范围/格式校验（端口 1–65535、超时 >0、SSID ≤32 字节、URL 以 https:// 开头）。（D08-new-009） 列为 D08-new-009 的必填证据（编号 S8945-2123）。 具体到 D08-new-009：配置变更后生效方式明确（重启或热更新），并记录日志（脱敏）。（D08-new-009）。 围绕 D08-new-009，ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end() 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D08-new-009）；该条对应记录编号 S8945-2123。

在执行记录中补充：启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback() 才算确认，否则重启回滚（补充：见「R05 专题：网络配置外置与校验（OTA 升级）」）。（D08-new-009），并由 D08-new-009 的验收清单核对（S8945-2123）。 结合 无线 OTA 升级、签名与回滚 的现场条件，把 SSID/端口/超时/重试等硬编码常量外置到 Kconfig/NVS/配置文件并校验：本页采用 无线 OTA 升级、签名与回滚 作为落地对象，示例值均标注条件（D08-new-009）；在 D08-new-009 中以 `idf.py menuconfig` 复验并登记 S8945-2123。 本页 S8945-2123 复算样例：0x11A1（CRC16）、73 B 载荷、-75 dBm、1 s、865/425 token、USD 0.000769，记录于 D08-new-009（补充：见「R05 专题：网络配置外置与校验（OTA 升级）」）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「R05 专题：网络配置外置与校验（OTA 升级）」）。（记录 S8945-2123/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S8945-2123/4）

检查 D08-new-009 时不要漏掉：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间；把它对应到编号 S8945-2123 的命令输出。 结合 网络配置外置与校验，HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启；若与预期不符，按 S8945-2123 回到原始证据定位（D08-new-009）。 对 D08-new-009 而言，典型故障现象：OTA 返回 HTTP 404/证书错误，这是后续判定与回归的依据（S8945-2123）。 本页 S8945-2123 复算样例：0x11A1（CRC16）、73 B 载荷、-75 dBm、1 s、865/425 token、USD 0.000769，记录于 D08-new-009（补充：见「R05 专题：网络配置外置与校验（OTA 升级）」）。

D08-new-009 记录的对象为 无线 OTA 升级、签名与回滚，主验证命令 `idf.py menuconfig`；本文用 网络配置外置与校验 组织事实、操作与反例，种子 8945 示例：帧长 73 B、CRC16=0x11A1、RSSI -75 dBm、退避 1 s、输入约 865 token/输出约 425 token（示例单价折算 USD 0.000769）（补充：见「R05 专题：网络配置外置与校验（OTA 升级）」）。（记录 S8945-2123/5） 示例值核对行（D08-new-009 / S8945-2123）：73 B、CRC16=0x11A1、-75 dBm、退避 1 s、token 865/425、费用 USD 0.000769。 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「R05 专题：网络配置外置与校验（OTA 升级）」）。（记录 S8945-2123/6）

对 D08-new-009 的验收而言，典型故障现象：新固件启动崩溃后被回滚；核对通过后登记 S8945-2123。 从风险控制角度，日志样例：E (5100) esp_https_ota: Server certificate validation failed；在 D08-new-009 中把它写成失败注入或回归用例（S8945-2123）。 在 D08-new-009 的证据表中补一行：配置无校验导致非法端口/超长 SSID（编号 S8945-2123）。

## 交付要点（8 条）（D08-new-009）

1. **范围与完成定义。** 处理「R05 专题：网络配置外置与校验（OTA 升级）」时先固定完成定义：以 `idf.py menuconfig` 复跑并满足「坏配置被拒绝并保留旧有效值」，改动范围限定在 无线 OTA 升级、签名与回滚，不顺手修改无关模块。 记录 D08-new-009：对象 无线 OTA 升级、签名与回滚，方法 网络配置外置与校验，验收命令 `idf.py menuconfig`。
2. **输入证据与上下文。** 把 ESP-IDF OTA 升级文档 的适用版本、章节与本地 `idf.py menuconfig` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 config-externalize，来源锚点 ESP-IDF OTA 升级文档，算例/预算 种子 8945 示例：帧长 73 B、CRC16=0x11A1、RSSI -75 dBm、退避 1 s、输入约 865 token/输出约 425 token（示例单价折算 USD 0.000769）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF OTA 升级文档 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D08-new-009：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D08-new-009：先执行 `idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D08-new-009）：坏配置被拒绝并保留旧有效值；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D08-new-009）：配置无校验导致非法端口/超长 SSID；次级风险 敏感项明文写 flash。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D08-new-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D08-new-009）：下次重跑 `idf.py menuconfig`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D08-new-009）

以下命令按 无线 OTA 升级、签名与回滚 与 网络配置外置与校验 的路径改写后执行，输出与版本需保存到证据目录（记录 D08-new-009）。

```bash
idf.py menuconfig
grep -rnE '#define.*(SSID|PASSWORD|BROKER|PORT)' src/
pytest tests/config_validation.py -q
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
# 证据保存与校验：种子 8945 示例：帧长 73 B、CRC16=0x11A1、RSSI -75 dBm、退避 1 s、输入约 865 token/输出约 425 token（示例单价折算 USD 0.000769）
sha256sum evidence_D08-new-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D08-new-009）

```json
{
  "topic": "config-externalize",
  "domain": "ota-update",
  "steps": [
    "盘点硬编码常量与默认值。",
    "定义 Kconfig/配置结构体与校验函数。"
  ],
  "checks": [
    "坏配置被拒绝并保留旧有效值",
    "敏感项加密存储",
    "配置版本迁移测试通过"
  ],
  "source": "ESP-IDF OTA 升级文档",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D08-new-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「R05 专题：网络配置外置与校验（OTA 升级）」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「R05 专题：网络配置外置与校验（OTA 升级）」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「R05 专题：网络配置外置与校验（OTA 升级）」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「R05 专题：网络配置外置与校验（OTA 升级）」核对：坏配置被拒绝并保留旧有效值 | 是否满足「坏配置被拒绝并保留旧有效值」 | 命令 `idf.py menuconfig` 输出/日志 | 通过 / 需复核（D08-new-009） |
| 检查维度 5 | 「R05 专题：网络配置外置与校验（OTA 升级）」核对：敏感项加密存储 | 是否满足「敏感项加密存储」 | 命令 `idf.py menuconfig` 输出/日志 | 通过 / 需复核（D08-new-009） |

## token/重试预算表（D08-new-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 865 token / 输出约 425 token | 按示例单价折算 USD 0.000769；种子 8945 示例：帧长 73 B、CRC16=0x11A1、RSSI -75 dBm、退避 1 s、输入约 865 token/输出约 425 token（示例单价折算 USD 0.000769） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -75 dBm，帧长 73 B，CRC16=0x11A1 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D08-new-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D08-new-009）

- **误区 1：** 把「配置无校验导致非法端口/超长 SSID」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D08-new-009）。 纠正：敏感项明文写 flash（记录 D08-new-009）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档 的适用版本/章节需与 无线 OTA 升级、签名与回滚 匹配（D08-new-009）。 纠正：升级后旧配置字段缺失崩溃（记录 D08-new-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 敏感项明文写 flash，必须保留失败输出与 diff（D08-new-009）。 纠正：配置项未脱敏打印日志（记录 D08-new-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8945 示例：帧长 73 B、CRC16=0x11A1、RSSI -75 dBm、退避 1 s、输入约 865 token/输出约 425 token（示例单价折算 USD 0.000769） 仅作口径说明，上板需仪器与环境记录（D08-new-009）。 纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D08-new-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D08-new-009）。 纠正：HTTPS 服务器证书/时间校验失败（记录 D08-new-009）。

## 交付前自查（D08-new-009）

- [ ] 坏配置被拒绝并保留旧有效值（D08-new-009）
- [ ] 敏感项加密存储（D08-new-009）
- [ ] 配置版本迁移测试通过（D08-new-009）
- [ ] 默认值可回退（D08-new-009）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D08-new-009）
- [ ] 断网/断电注入后设备仍能回滚启动（D08-new-009）
- [ ] 已保存 `idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D08-new-009）
- [ ] 已核对 ESP-IDF OTA 升级文档 的适用版本/章节并标注来源（D08-new-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D08-new-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D08-new-009）

## 关联页面（D08-new-009）

- R05 配套深化页：[r05-deepen-009-config-externalize-team-seat.md](r05-deepen-009-config-externalize-team-seat.md)
- 同模块关联：[r05-008-table-driven-statemachine.md](r05-008-table-driven-statemachine.md)
- 跨模块阅读 D11：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)

## 来源与核验日期（D08-new-009）

以下来源用于「R05 专题：网络配置外置与校验（OTA 升级）」R05 口径核对（记录 D08-new-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-009）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-009）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-009）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-009）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-009）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-009）
