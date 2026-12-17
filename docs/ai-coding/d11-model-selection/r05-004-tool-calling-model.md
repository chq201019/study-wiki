---
title: "R05 专题：工具调用能力选型（OTA 升级）"
description: "按 MCP/函数调用的参数准确率、多步编排与错误恢复选择模型；结合 无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r05", "本地与云端模型选型", "新写", "ota-update", "topic/ota"]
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

# R05 专题：工具调用能力选型（OTA 升级）

「R05 专题：工具调用能力选型（OTA 升级）」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D11-new-004）。 本页按 工具调用能力选型 组织：验收命令为 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…`，通过标准为「端到端成功率达标」，核验日期 2026-12-16；算例口径 种子 1514 示例：帧长 82 B、CRC16=0xB0CA、RSSI -69 dBm、退避 16 s、输入约 434 token/输出约 194 token（示例单价折算 USD 0.000363）。

## 输入与约束锚点：R05 专题：工具调用能力选型（OTA…（D11-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D11-new-004 |
| 主题焦点 | 按 MCP/函数调用的参数准确率、多步编排与错误恢复选择模型；结合 无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义… · 记录 D11-new-004 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D11-new-004 |
| 寄存器/环境/约束 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… · 记录 D11-new-004 |
| 主验证命令 | `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…` · 记录 D11-new-004 |
| 验收指标 | 端到端成功率达标 · 记录 D11-new-004 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D11-new-004 |

## 寄存器与命令速查：R05 专题：工具调用能力选型（OTA 升级…（D11-new-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D11-new-004） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1514 示例：帧长 82 B、CRC16=0xB0CA、RSSI -69 dBm、退避 16 s、输入约 434 token/输出约 194 token（示例单价折算 USD 0.000363） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D11-new-004 的版本、链接与复查周期 |

## 10 条具体事实（D11-new-004）

- **事实 1：** 评估工具调用：schema 遵循、参数类型/枚举正确、何时不该调用工具、失败后重试。（D11-new-004）
- **事实 2：** 用 20+ 条真实 MCP 工具任务（抓包/串口/查寄存器）测端到端成功率而非单轮 JSON。（D11-new-004）
- **事实 3：** 多步任务关注上下文管理与工具结果噪声抵抗（日志中的注入文本）。（D11-new-004）
- **事实 4：** 考虑工具数量多时的选择准确率与 token 开销。（D11-new-004）
- **事实 5：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D11-new-004）
- **事实 6：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end() 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D11-new-004）
- **事实 7：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback() 才算确认，否则重启回滚。（D11-new-004）
- **事实 8：** esp_ota_get_state_partition() 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D11-new-004）
- **事实 9：** 按 MCP/函数调用的参数准确率、多步编排与错误恢复选择模型：本页采用 无线 OTA 升级、签名与回滚 作为落地对象，示例值均标注条件（D11-new-004）
- **事实 10：** 种子 1514 示例：帧长 82 B、CRC16=0xB0CA、RSSI -69 dBm、退避 16 s、输入约 434 token/输出约 194 token（示例单价折算 USD 0.000363）（D11-new-004）

## 对象拆解与边界：R05 专题：工具调用能力选型（OTA…（D11-new-004）

把「R05 专题：工具调用能力选型（OTA 升级）」当作一次可复跑的小工程（D11-new-004）：对象 无线 OTA 升级、签名与回滚，关键约束 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，并用 工具调用能力选型 固定变量。（记录 S1514-8992/1） 每条结论都对应 ESP-IDF OTA 升级文档 的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D11-new-004）。（记录 S1514-8992/2）

复核清单第 D11-new-004 项：多步任务关注上下文管理与工具结果噪声抵抗（日志中的注入文本）。（D11-new-004）（编号 S1514-8992）。 具体到 D11-new-004：ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D11-new-004）。 具体到 D11-new-004：启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback() 才算确认，否则重启回滚。（D11-new-004）。

结合 无线 OTA 升级、签名与回滚 的现场条件，esp_ota_get_state_partition() 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D11-new-004）；在 D11-new-004 中以 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…` 复验并登记 S1514-8992。 另一条可核验信息：种子 1514 示例：帧长 82 B、CRC16=0xB0CA、RSSI -69 dBm、退避 16 s、输入约 434 token/输出约 194 token（示例单价折算 USD 0.000363）（D11-new-004）；它决定 无线 OTA 升级、签名与回滚 的排错顺序与回退点（D11-new-004 / S1514-8992）。 本页 S1514-8992 复算样例：0xB0CA（CRC16）、82 B 载荷、-69 dBm、16 s、434/194 token、USD 0.000363，记录于 D11-new-004。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF OTA 升级文档 的版本与访问日期（补充：见「R05 专题：工具调用能力选型（OTA 升级）」）。（记录 S1514-8992/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 无线 OTA 升级、签名与回滚 故障先读本页清单避免重复踩坑。（记录 S1514-8992/4）

在 D11-new-004 的核查（编号 S1514-8992）中，esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback() 确认；CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE。 结合 工具调用能力选型，HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查；若与预期不符，按 S1514-8992 回到原始证据定位（D11-new-004）。 对 D11-new-004 的验收而言，典型故障现象：写到 99% 重启后仍运行旧版本；核对通过后登记 S1514-8992。 编号 S1514-8992（D11-new-004）的算例条件：CRC16=0xB0CA，帧长 82 B，信号 -69 dBm，重试退避 16 s，预算 434+194 token（USD 0.000363）。

D11-new-004 记录的对象为 无线 OTA 升级、签名与回滚，主验证命令 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…`；本文用 工具调用能力选型 组织事实、操作与反例，种子 1514 示例：帧长 82 B、CRC16=0xB0CA、RSSI -69 dBm、退避 16 s、输入约 434 token/输出约 194 token（示例单价折算 USD 0.000363）。（记录 S1514-8992/5） 本页 S1514-8992 复算样例：0xB0CA（CRC16）、82 B 载荷、-69 dBm、16 s、434/194 token、USD 0.000363，记录于 D11-new-004。 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「R05 专题：工具调用能力选型（OTA 升级）」）。（记录 S1514-8992/6）

对 D11-new-004 的验收而言，日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff；核对通过后登记 S1514-8992。 在 无线 OTA 升级、签名与回滚 任务里，日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB，随后用 D11-new-004/S1514-8992 的记录对照预期。 工作底稿里应保留这一条：准备工具 schema 与任务集（D11-new-004 / S1514-8992）。

## 核心操作要点（8 条）（D11-new-004）

1. **范围与完成定义。** 「R05 专题：工具调用能力选型（OTA 升级）」的第一约束是边界：对象 无线 OTA 升级、签名与回滚，方法 工具调用能力选型，禁止把示例值当实测，任何范围外优化另立任务。 记录 D11-new-004：对象 无线 OTA 升级、签名与回滚，方法 工具调用能力选型，验收命令 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF OTA 升级文档，噪声日志先裁剪并保留行号。 本页输入标识 tool-calling-model，来源锚点 ESP-IDF OTA 升级文档，算例/预算 种子 1514 示例：帧长 82 B、CRC16=0xB0CA、RSSI -69 dBm、退避 16 s、输入约 434 token/输出约 194 token（示例单价折算 USD 0.000363）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF OTA 升级文档 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D11-new-004：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition() 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D11-new-004：先执行 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D11-new-004）：端到端成功率达标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D11-new-004）：只测单轮 JSON 不测编排；次级风险 工具描述模糊导致误选。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D11-new-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D11-new-004）：下次重跑 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…`，更新来源日期与遗留项清单。

## 可执行示例与模板（D11-new-004）

以下命令按 无线 OTA 升级、签名与回滚 与 工具调用能力选型 的路径改写后执行，输出与版本需保存到证据目录（记录 D11-new-004）。

```bash
python3 tools/toolcall_bench.py --model modelA --suite mcp_tasks.json
python3 tools/toolcall_bench.py --model modelB --suite mcp_tasks.json
OpenTelemetry/网关日志查看每次 tool_call 参数
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
# 证据保存与校验：种子 1514 示例：帧长 82 B、CRC16=0xB0CA、RSSI -69 dBm、退避 16 s、输入约 434 token/输出约 194 token（示例单价折算 USD 0.000363）
sha256sum evidence_D11-new-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D11-new-004）

```json
{
  "topic": "tool-calling-model",
  "domain": "ota-update",
  "steps": [
    "准备工具 schema 与任务集。",
    "统计调用成功率、参数错误率、多余工具调用率。"
  ],
  "checks": [
    "端到端成功率达标",
    "参数错误率可接受",
    "注入文本不触发越权调用"
  ],
  "source": "ESP-IDF OTA 升级文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D11-new-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「R05 专题：工具调用能力选型（OTA 升级）」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「R05 专题：工具调用能力选型（OTA 升级）」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「R05 专题：工具调用能力选型（OTA 升级）」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「R05 专题：工具调用能力选型（OTA 升级）」核对：端到端成功率达标 | 是否满足「端到端成功率达标」 | 命令 `python3 tools/toolcall_bench.py --model… | 通过 / 需复核（D11-new-004） |
| 检查维度 5 | 「R05 专题：工具调用能力选型（OTA 升级）」核对：参数错误率可接受 | 是否满足「参数错误率可接受」 | 命令 `python3 tools/toolcall_bench.py --model… | 通过 / 需复核（D11-new-004） |

## 预算与权限边界表（D11-new-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 434 token / 输出约 194 token | 按示例单价折算 USD 0.000363；种子 1514 示例：帧长 82 B、CRC16=0xB0CA、RSSI -69 dBm、退避 16 s、输入约 434 token/输出约 194 token（示例单价折算 USD 0.000363） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -69 dBm，帧长 82 B，CRC16=0xB0CA | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D11-new-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D11-new-004）

- **误区 1：** 把「只测单轮 JSON 不测编排」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D11-new-004）。 纠正：工具描述模糊导致误选（记录 D11-new-004）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档 的适用版本/章节需与 无线 OTA 升级、签名与回滚 匹配（D11-new-004）。 纠正：忽略错误重试成本（记录 D11-new-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 工具描述模糊导致误选，必须保留失败输出与 diff（D11-new-004）。 纠正：温度过高参数不稳定（记录 D11-new-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1514 示例：帧长 82 B、CRC16=0xB0CA、RSSI -69 dBm、退避 16 s、输入约 434 token/输出约 194 token（示例单价折算 USD 0.000363） 仅作口径说明，上板需仪器与环境记录（D11-new-004）。 纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D11-new-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D11-new-004）。 纠正：HTTPS 服务器证书/时间校验失败（记录 D11-new-004）。

## 验收检查清单（D11-new-004）

- [ ] 端到端成功率达标（D11-new-004）
- [ ] 参数错误率可接受（D11-new-004）
- [ ] 注入文本不触发越权调用（D11-new-004）
- [ ] 成本/延迟记录（D11-new-004）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D11-new-004）
- [ ] 断网/断电注入后设备仍能回滚启动（D11-new-004）
- [ ] 已保存 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…` 的原始输出、退出码与版本/日期（2026-12-16…（D11-new-004）
- [ ] 已核对 ESP-IDF OTA 升级文档 的适用版本/章节并标注来源（D11-new-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D11-new-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D11-new-004）

## 关联页面（D11-new-004）

- R05 配套深化页：[r05-deepen-004-tool-calling-model-mcp-perm.md](r05-deepen-004-tool-calling-model-mcp-perm.md)
- 同模块关联：[r05-009-latency-cost-match.md](r05-009-latency-cost-match.md)
- 跨模块阅读 D14：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)

## 来源与访问日期（D11-new-004）

以下来源用于「R05 专题：工具调用能力选型（OTA 升级）」R05 口径核对（记录 D11-new-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-004）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-004）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-004）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-004）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-004）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-004）
