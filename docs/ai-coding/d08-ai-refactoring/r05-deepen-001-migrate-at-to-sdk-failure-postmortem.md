---
title: "深化：AT 指令迁移到原生 SDK：OTA 升级 R05 实战——失败案例复盘"
description: "失败案例复盘：围绕「AT 指令迁移到原生 SDK：OTA 升级 R05 实战」补充 无线 OTA 升级、签名与回滚 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r05", "AI 辅助重构与迁移", "深化", "r05-独立深化", "ota-update", "topic/ota"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R05
base_page: "d08-ai-refactoring/r05-001-migrate-at-to-sdk.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：AT 指令迁移到原生 SDK：OTA 升级 R05 实战——失败案例复盘

「深化：AT 指令迁移到原生 SDK：OTA 升级 R05 实战——失败案例复盘」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D08-deepen-001）。 本页按 失败案例复盘 组织：验收命令为 `git diff --stat`，通过标准为「旧 AT 用例 100% 在新后端通过」，核验日期 2026-12-16；算例口径 种子 8182 示例：帧长 30 B、CRC16=0x5F16、RSSI -82 dBm、退避 4 s、输入约 1502 token/输出约 142 token（示例单价折算 USD 0.000621）。

## 场景事实卡：深化：AT 指令迁移到原生 SDK…（D08-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D08-deepen-001 |
| 主题焦点 | 失败案例复盘：围绕「AT 指令迁移到原生 SDK：OTA 升级 R05 实战」补充 无线 OTA 升级、签名与回滚 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D08-deepen-001 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D08-deepen-001 |
| 寄存器/环境/约束 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… · 记录 D08-deepen-001 |
| 主验证命令 | `git diff --stat` · 记录 D08-deepen-001 |
| 验收指标 | 旧 AT 用例 100% 在新后端通过 · 记录 D08-deepen-001 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D08-deepen-001 |

## 关键字段与命令速查表：深化：AT 指令迁移到原生 SDK：OTA…（D08-deepen-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D08-deepen-001） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8182 示例：帧长 30 B、CRC16=0x5F16、RSSI -82 dBm、退避 4 s、输入约 1502 token/输出约 142 token（示例单价折算 USD 0.000621） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D08-deepen-001 的版本、链接与复查周期 |

## 本页事实清单（D08-deepen-001）

- **事实 1：** 先抽象 transport/事件接口，再并行实现 AT 与 SDK 两个后端，按同一状态机跑回归。（D08-deepen-001）
- **事实 2：** AT 命令错误处理（ERROR/+CME ERROR）对应 SDK 返回码与事件，建立映射表。（D08-deepen-001）
- **事实 3：** AT 的 +IPD 流式数据换成 socket/事件回调后，需保留分帧与背压逻辑。（D08-deepen-001）
- **事实 4：** 迁移顺序：配网→TCP 连接→MQTT→OTA，每步灰度并保留回退开关。（D08-deepen-001）
- **事实 5：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D08-deepen-001）
- **事实 6：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end() 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D08-deepen-001）
- **事实 7：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback() 才算确认，否则重启回滚。（D08-deepen-001）
- **事实 8：** esp_ota_get_state_partition() 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D08-deepen-001）
- **事实 9：** 把外置 AT 模组的 Wi-Fi/MQTT 逻辑迁移到 ESP-IDF/NCS 原生 API，保留状态机与验收：本页采用 无线 OTA 升级、签名与回滚 作为落地对象，示例值均标注条件（D08-deepen-001）
- **事实 10：** 种子 8182 示例：帧长 30 B、CRC16=0x5F16、RSSI -82 dBm、退避 4 s、输入约 1502 token/输出约 142 token（示例单价折算 USD 0.000621）（D08-deepen-001）

## 工程场景与边界条件：深化：AT 指令迁移到原生 SDK…（D08-deepen-001）

「深化：AT 指令迁移到原生 SDK：OTA 升级 R05 实战——失败案例复盘」（D08-deepen-001）不假设读者记住手册细节，先把 无线 OTA 升级、签名与回滚 的寄存器/协议字段与 失败案例复盘 的观测点放到同一证据目录。（记录 S8182-4210/1） 如果 ESP-IDF OTA 升级文档 的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S8182-4210/2）

记录 D08-deepen-001 的关键前提：日志样例：E (5100) esp_https_ota: Server certificate validation failed；对应 S8182-4210 的证据文件。 复核 D08-deepen-001 时逐字确认：迁移后 keepalive/重连策略变化未回归（S8182-4210）。 现场核对项（D08-deepen-001）：旧 AT 用例 100% 在新后端通过，同时保留 S8182-4210 的原始输出。

结合 无线 OTA 升级、签名与回滚 的现场条件，冻结 AT 版行为与测试用例/抓包基线；在 D08-deepen-001 中以 `git diff --stat` 复验并登记 S8182-4210。 把上述事实落到 无线 OTA 升级、签名与回滚 场景：逐模块切换并跑回归/弱网测试，最终以 `git diff --stat` 输出复核（D08-deepen-001 / S8182-4210）。 对 D08-deepen-001 的预算口径（S8182-4210）：输入 1502 token、输出 142 token、折算 USD 0.000621；伴随 0x5F16/30 B/-82 dBm/4 s 的复算参数（补充：见「深化：AT 指令迁移到原生 SDK：OTA 升级 R05 实战——失败案例复盘」）。

团队复用时把本页的检查清单和模板放入 无线 OTA 升级、签名与回滚 的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「深化：AT 指令迁移到原生 SDK：OTA 升级 R05 实战——失败案例复盘」）。（记录 S8182-4210/3） 完成后把本页 D08-deepen-001 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S8182-4210/4）

复核 D08-deepen-001 时逐字确认：AT 命令错误处理（ERROR/+CME ERROR）对应 SDK 返回码与事件，建立映射表。（D08-deepen-001）（S8182-4210）。 结合 无线 OTA 升级、签名与回滚 的现场条件，迁移顺序：配网→TCP 连接→MQTT→OTA，每步灰度并保留回退开关。（D08-deepen-001）；在 D08-deepen-001 中以 `git diff --stat` 复验并登记 S8182-4210。 围绕 D08-deepen-001，ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end() 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D08-deepen-001）；该条对应记录编号 S8182-4210。 对 D08-deepen-001 的预算口径（S8182-4210）：输入 1502 token、输出 142 token、折算 USD 0.000621；伴随 0x5F16/30 B/-82 dBm/4 s 的复算参数（补充：见「深化：AT 指令迁移到原生 SDK：OTA 升级 R05 实战——失败案例复盘」）。

面向 无线 OTA 升级、签名与回滚 的「深化：AT 指令迁移到原生 SDK：OTA 升级 R05 实战——失败案例复盘」（D08-deepen-001）：先列 失败案例复盘 的输入/输出与判定阈值，再运行 `git diff --stat` 对照结果。（记录 S8182-4210/5） 编号 S8182-4210（D08-deepen-001）的算例条件：CRC16=0x5F16，帧长 30 B，信号 -82 dBm，重试退避 4 s，预算 1502+142 token（USD 0.000621）。 最终交付包含：证据包、命令记录、种子 8182 示例：帧长 30 B、CRC16=0x5F16、RSSI -82 dBm、退避 4 s、输入约 1502 token/输出约 142 token（示例单价折算 USD 0.000621） 的预算说明、风险清单与验收签字。（记录 S8182-4210/6）

现场核对项（D08-deepen-001）：esp_ota_get_state_partition() 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D08-deepen-001），同时保留 S8182-4210 的原始输出。 在执行记录中补充：种子 8182 示例：帧长 30 B、CRC16=0x5F16、RSSI -82 dBm、退避 4 s、输入约 1502 token/输出约 142 token（示例单价折算 USD 0.000621）（D08-deepen-001），并由 D08-deepen-001 的验收清单核对（S8182-4210）。 复核 D08-deepen-001 时逐字确认：esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE（S8182-4210）。

## 核心操作要点（8 条）（D08-deepen-001）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `git diff --stat` 的退出码/摘要，再决定是否修改配置或代码。 记录 D08-deepen-001：对象 无线 OTA 升级、签名与回滚，方法 失败案例复盘，验收命令 `git diff --stat`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 migrate-at-to-sdk-failure-postmortem，来源锚点 ESP-IDF OTA 升级文档，算例/预算 种子 8182 示例：帧长 30 B、CRC16=0x5F16、RSSI -82 dBm、退避 4 s、输入约 1502 token/输出约 142 token（示例单价折算 USD 0.000621）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 8182 示例：帧长 30 B、CRC16=0x5F16、RSSI -82 dBm、退避 4 s、输入约 1502 token/输出约 142 token（示例单价折算 USD 0.000621） 仅用于说明计算口径。 核验口径 D08-deepen-001：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D08-deepen-001：先执行 `git diff --stat` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 旧 AT 用例 100% 在新后端通过 与异常路径；保留 `git diff --stat` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D08-deepen-001）：旧 AT 用例 100% 在新后端通过；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：迁移后 keepalive/重连策略变化未回归；次级风险：AT 错误码语义丢失。两者都应写成反例/失败注入并加入回归集。 反例记录（D08-deepen-001）：迁移后 keepalive/重连策略变化未回归；次级风险 AT 错误码语义丢失。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D08-deepen-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D08-deepen-001）：下次重跑 `git diff --stat`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D08-deepen-001）

以下命令按 无线 OTA 升级、签名与回滚 与 失败案例复盘 的路径改写后执行，输出与版本需保存到证据目录（记录 D08-deepen-001）（补充：见「深化：AT 指令迁移到原生 SDK：OTA 升级 R05 实战——失败案例复盘」）。

```bash
git diff --stat
pytest tests/network -q
idf.py -p /dev/ttyUSB0 monitor
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
# 证据保存与校验：种子 8182 示例：帧长 30 B、CRC16=0x5F16、RSSI -82 dBm、退避 4 s、输入约 1502 token/输出约 142 token（示例单价折算 USD 0.000621）
sha256sum evidence_D08-deepen-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D08-deepen-001）

```json
{
  "topic": "migrate-at-to-sdk",
  "domain": "ota-update",
  "steps": [
    "冻结 AT 版行为与测试用例/抓包基线。",
    "抽出网络适配层接口，实现 SDK 后端。"
  ],
  "checks": [
    "旧 AT 用例 100% 在新后端通过",
    "弱网/重连指标不退化",
    "错误码映射有文档和单测"
  ],
  "source": "ESP-IDF OTA 升级文档",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D08-deepen-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：AT 指令迁移到原生 SDK：OTA 升级…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：AT 指令迁移到原生 SDK：OTA 升级…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：AT 指令迁移到原生 SDK：OTA 升级…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：AT 指令迁移到原生 SDK：OTA 升级…」核对：旧 AT 用例 100% 在新后端通过 | 是否满足「旧 AT 用例 100% 在新后端通过」 | 命令 `git diff --stat` 输出/日志 | 通过 / 需复核（D08-deepen-001） |
| 检查维度 5 | 「深化：AT 指令迁移到原生 SDK：OTA 升级…」核对：弱网/重连指标不退化 | 是否满足「弱网/重连指标不退化」 | 命令 `git diff --stat` 输出/日志 | 通过 / 需复核（D08-deepen-001） |

## 时间窗口与预算（D08-deepen-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1502 token / 输出约 142 token | 按示例单价折算 USD 0.000621；种子 8182 示例：帧长 30 B、CRC16=0x5F16、RSSI -82 dBm、退避 4 s、输入约 1502 token/输出约 142 token（示例单价折算 USD 0.000621） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -82 dBm，帧长 30 B，CRC16=0x5F16 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D08-deepen-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D08-deepen-001）

- **误区 1：** 把「迁移后 keepalive/重连策略变化未回归」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D08-deepen-001）。 纠正：AT 错误码语义丢失（记录 D08-deepen-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档 的适用版本/章节需与 无线 OTA 升级、签名与回滚 匹配（D08-deepen-001）。 纠正：流式数据分帧被破坏（记录 D08-deepen-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 AT 错误码语义丢失，必须保留失败输出与 diff（D08-deepen-001）。 纠正：一次性删除旧实现无法回滚（记录 D08-deepen-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8182 示例：帧长 30 B、CRC16=0x5F16、RSSI -82 dBm、退避 4 s、输入约 1502 token/输出约 142 token（示例单价折算 USD 0.000621） 仅作口径说明，上板需仪器与环境记录（D08-deepen-001）。 纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D08-deepen-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D08-deepen-001）。 纠正：HTTPS 服务器证书/时间校验失败（记录 D08-deepen-001）。

## 交付前自查（D08-deepen-001）

- [ ] 旧 AT 用例 100% 在新后端通过（D08-deepen-001）
- [ ] 弱网/重连指标不退化（D08-deepen-001）
- [ ] 错误码映射有文档和单测（D08-deepen-001）
- [ ] 可配置回退到旧后端（D08-deepen-001）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D08-deepen-001）
- [ ] 断网/断电注入后设备仍能回滚启动（D08-deepen-001）
- [ ] 已保存 `git diff --stat` 的原始输出、退出码与版本/日期（2026-12-16）（D08-deepen-001）
- [ ] 已核对 ESP-IDF OTA 升级文档 的适用版本/章节并标注来源（D08-deepen-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D08-deepen-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D08-deepen-001）

## 关联页面（D08-deepen-001）

- R05 基础页：[r05-001-migrate-at-to-sdk.md](r05-001-migrate-at-to-sdk.md)
- 同模块关联：[r05-deepen-003-mqtt-lib-swap-automation.md](r05-deepen-003-mqtt-lib-swap-automation.md)
- 跨模块阅读 D11：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)

## 来源与访问日期（D08-deepen-001）

以下来源用于「深化：AT 指令迁移到原生 SDK：OTA 升级 R05…」R05 口径核对（记录 D08-deepen-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-001）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-001）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-001）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-001）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-001）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-deepen-001）
