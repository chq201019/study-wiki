---
title: "深化：专题：工具调用能力选型（OTA 升级）——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕「 专题：工具调用能力选型（OTA 升级）」补充无线 OTA 升级、签名与回滚场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d11", "本地与云端模型选型", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d11-model-selection/r05-004-tool-calling-model.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 专题：工具调用能力选型（OTA 升级）——MCP 工具权限与数据外发

「深化：专题：工具调用能力选型（OTA 升级）——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D11-deepen-004）。本页按 MCP 工具权限与数据外发组织：验收命令为 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…`，通过标准为「端到端成功率达标」，核验日期 2026-12-16；算例口径种子 1527 示例：帧长 95 B、CRC16=0xDEC7、RSSI -82 dBm、退避 4 s、输入约 447 token/输出约 207 token（示例单价折算 USD 0.000382）。

## 事实速查与参数表：深化：专题：工具调用能力选型…（D11-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D11-deepen-004 |
| 主题焦点 | MCP 工具权限与数据外发：围绕「 专题：工具调用能力选型（OTA 升级）」补充无线 OTA 升级、签名与回滚场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D11-deepen-004 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D11-deepen-004 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D11-deepen-004 |
| 主验证命令 | `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…` · 记录 D11-deepen-004 |
| 验收指标 | 端到端成功率达标 · 记录 D11-deepen-004 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D11-deepen-004 |

## 参数、时序与日志速查：深化：专题：工具调用能力选型（OTA…（D11-deepen-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D11-deepen-004） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1527 示例：帧长 95 B、CRC16=0xDEC7、RSSI -82 dBm、退避 4 s、输入约 447 token/输出约 207 token（示例单价折算 USD 0.000382） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D11-deepen-004 的版本、链接与复查周期 |

## 核验事实列表（D11-deepen-004）

- **事实 1：** 评估工具调用：schema 遵循、参数类型/枚举正确、何时不该调用工具、失败后重试。（D11-deepen-004）
- **事实 2：** 用 20+ 条真实 MCP 工具任务（抓包/串口/查寄存器）测端到端成功率而非单轮 JSON。（D11-deepen-004）
- **事实 3：** 多步任务关注上下文管理与工具结果噪声抵抗（日志中的注入文本）。（D11-deepen-004）
- **事实 4：** 考虑工具数量多时的选择准确率与 token 开销。（D11-deepen-004）
- **事实 5：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D11-deepen-004）
- **事实 6：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D11-deepen-004）
- **事实 7：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D11-deepen-004）
- **事实 8：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D11-deepen-004）
- **事实 9：** 按 MCP/函数调用的参数准确率、多步编排与错误恢复选择模型：本页采用无线 OTA 升级、签名与回滚作为落地对象，示例值均标注条件（D11-deepen-004）
- **事实 10：** 种子 1527 示例：帧长 95 B、CRC16=0xDEC7、RSSI -82 dBm、退避 4 s、输入约 447 token/输出约 207 token（示例单价折算 USD 0.000382）（D11-deepen-004）

## 工程边界与上下文：深化：专题：工具调用能力选型…（D11-deepen-004）

本页 D11-deepen-004 的讨论边界限定在无线 OTA 升级、签名与回滚：不做无关 refactor，只围绕 MCP 工具权限与数据外发收集可验证证据，种子 1527 示例：帧长 95 B、CRC16=0xDEC7、RSSI -82 dBm、退避 4 s、输入约 447 token/输出约 207 token（示例单价折算 USD 0.000382）。（记录 S1527-2234/1） 风险前置检查：只测单轮 JSON 不测编排；同时避免工具描述模糊导致误选。两项都要写成失败注入或回归用例（补充：见「深化：专题：工具调用能力选型（OTA 升级）——MCP 工具权限与数据外发」）。（记录 S1527-2234/2）

围绕 D11-deepen-004，典型故障现象：写到 99% 重启后仍运行旧版本；该条对应记录编号 S1527-2234。现场核对项（D11-deepen-004）：日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff，同时保留 S1527-2234 的原始输出。记录 D11-deepen-004 的关键前提：日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB；对应 S1527-2234 的证据文件。

从无线 OTA 升级、签名与回滚的观测点出发，只测单轮 JSON 不测编排；D11-deepen-004 的复跑结果记入 S1527-2234。把上述事实落到无线 OTA 升级、签名与回滚场景：统计调用成功率、参数错误率、多余工具调用率，最终以 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…` 输出复核（D11-deepen-004 / S1527-2234）。对 D11-deepen-004 的预算口径（S1527-2234）：输入 447 token、输出 207 token、折算 USD 0.000382；伴随 0xDEC7/95 B/-82 dBm/4 s 的复算参数。

若日志或抓包与预期不符，先复核 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED… 与版本信息，再调整假设（D11-deepen-004）（补充：见「深化：专题：工具调用能力选型（OTA 升级）——MCP 工具权限与数据外发」）。（记录 S1527-2234/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S1527-2234/4）

检查 D11-deepen-004 时不要漏掉：评估工具调用：schema 遵循、参数类型/枚举正确、何时不该调用工具、失败后重试。（D11-deepen-004）；把它对应到编号 S1527-2234 的命令输出。针对 MCP 工具权限与数据外发的落地：多步任务关注上下文管理与工具结果噪声抵抗（日志中的注入文本）。（D11-deepen-004）；把 D11-deepen-004 的判定结果写入 S1527-2234。在 D11-deepen-004 的核查（编号 S1527-2234）中，ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D11-deepen-004）。记录 D11-deepen-004/S1527-2234 的示例参数：95 B 帧、0xDEC7 校验、-82 dBm、4 s 退避、447/207 token（USD 0.000382）。

对「深化：专题：工具调用能力选型（OTA 升级）——MCP 工具权限与数据外发」而言（D11-deepen-004），最省时间的顺序是先核对 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，再按 MCP 工具权限与数据外发执行并保留 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…` 的原始输出。（记录 S1527-2234/5） 记录 D11-deepen-004/S1527-2234 的示例参数：95 B 帧、0xDEC7 校验、-82 dBm、4 s 退避、447/207 token（USD 0.000382）。遗留项须写清影响范围、临时绕过方式与到期复查日；D11-deepen-004 记录不得只留结论。（记录 S1527-2234/6）

围绕 D11-deepen-004，启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D11-deepen-004）；该条对应记录编号 S1527-2234。从风险控制角度，按 MCP/函数调用的参数准确率、多步编排与错误恢复选择模型：本页采用无线 OTA 升级、签名与回滚作为落地对象，示例值均标注条件（D11-deepen-004）；在 D11-deepen-004 中把它写成失败注入或回归用例（S1527-2234）。具体到 D11-deepen-004：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间。

## 实践要点速览（8 条）（D11-deepen-004）

1. **范围与完成定义。** 「深化：专题：工具调用能力选型（OTA 升级）——MCP 工具权限与数据外发」的第一约束是边界：对象无线 OTA 升级、签名与回滚，方法 MCP 工具权限与数据外发，禁止把示例值当实测，任何范围外优化另立任务。记录 D11-deepen-004：对象无线 OTA 升级、签名与回滚，方法 MCP 工具权限与数据外发，验收命令 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-calling-model-mcp-perm，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 1527 示例：帧长 95 B、CRC16=0xDEC7、RSSI -82 dBm、退避 4 s、输入约 447 token/输出约 207 token（示例单价折算 USD 0.000382）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 1527 示例：帧长 95 B、CRC16=0xDEC7、RSSI -82 dBm、退避 4 s、输入约 447 token/输出约 207 token（示例单价折算 USD 0.000382） 仅用于说明计算口径。核验口径 D11-deepen-004：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D11-deepen-004：先执行 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖端到端成功率达标与异常路径；保留 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D11-deepen-004）：端到端成功率达标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D11-deepen-004）：只测单轮 JSON 不测编排；次级风险工具描述模糊导致误选。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 1527 示例：帧长 95 B、CRC16=0xDEC7、RSSI -82 dBm、退避 4 s、输入约 447 token/输出约 207 token（示例单价折算 USD 0.000382） 记录。边界记录（D11-deepen-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D11-deepen-004）：下次重跑 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D11-deepen-004）

以下命令按无线 OTA 升级、签名与回滚与 MCP 工具权限与数据外发的路径改写后执行，输出与版本需保存到证据目录（记录 D11-deepen-004）。

```bash
python3 tools/toolcall_bench.py --model modelA --suite mcp_tasks.json
python3 tools/toolcall_bench.py --model modelB --suite mcp_tasks.json
OpenTelemetry/网关日志查看每次 tool_call 参数
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
# 证据保存与校验：种子 1527 示例：帧长 95 B、CRC16=0xDEC7、RSSI -82 dBm、退避 4 s、输入约 447 token/输出约 207 token（示例单价折算 USD 0.000382）
sha256sum evidence_D11-deepen-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D11-deepen-004）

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

## 风险与证据矩阵（D11-deepen-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：专题：工具调用能力选型（OTA 升级…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：专题：工具调用能力选型（OTA 升级…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：专题：工具调用能力选型（OTA 升级…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：专题：工具调用能力选型（OTA 升级…」核对：端到端成功率达标 | 是否满足「端到端成功率达标」 | 命令 `python3 tools/toolcall_bench.py --model… | 通过 / 需复核（D11-deepen-004） |
| 检查维度 5 | 「深化：专题：工具调用能力选型（OTA 升级…」核对：参数错误率可接受 | 是否满足「参数错误率可接受」 | 命令 `python3 tools/toolcall_bench.py --model… | 通过 / 需复核（D11-deepen-004） |

## 预算、重试与时间口径（D11-deepen-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 447 token / 输出约 207 token | 按示例单价折算 USD 0.000382；种子 1527 示例：帧长 95 B、CRC16=0xDEC7、RSSI -82 dBm、退避 4 s、输入约 447 token/输出约 207 token（示例单价折算 USD 0.000382） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -82 dBm，帧长 95 B，CRC16=0xDEC7 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D11-deepen-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D11-deepen-004）

- **误区 1：** 把「只测单轮 JSON 不测编排」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D11-deepen-004）。纠正：工具描述模糊导致误选（记录 D11-deepen-004）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D11-deepen-004）。纠正：忽略错误重试成本（记录 D11-deepen-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖工具描述模糊导致误选，必须保留失败输出与 diff（D11-deepen-004）。纠正：温度过高参数不稳定（记录 D11-deepen-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1527 示例：帧长 95 B、CRC16=0xDEC7、RSSI -82 dBm、退避 4 s、输入约 447 token/输出约 207 token（示例单价折算 USD 0.000382） 仅作口径说明，上板需仪器与环境记录（D11-deepen-004）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D11-deepen-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D11-deepen-004）。纠正：HTTPS 服务器证书/时间校验失败（记录 D11-deepen-004）。

## 签字前检查（D11-deepen-004）

- [ ] 端到端成功率达标（D11-deepen-004）
- [ ] 参数错误率可接受（D11-deepen-004）
- [ ] 注入文本不触发越权调用（D11-deepen-004）
- [ ] 成本/延迟记录（D11-deepen-004）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D11-deepen-004）
- [ ] 断网/断电注入后设备仍能回滚启动（D11-deepen-004）
- [ ] 已保存 `python3 tools/toolcall_bench.py --model modelA --suite mcp_tas…` 的原始输出、退出码与版本/日期（2026-12-16…（D11-deepen-004）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D11-deepen-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D11-deepen-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D11-deepen-004）

## 相关条目（D11-deepen-004）

- 基础页：[r05-004-tool-calling-model.md](r05-004-tool-calling-model.md)
- 同模块关联：[r05-deepen-007-privacy-onprem-audit-license.md](r05-deepen-007-privacy-onprem-audit-license.md)
- 跨模块阅读 D14：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)

## 来源与核验日期（D11-deepen-004）

以下来源用于「深化：专题：工具调用能力选型（OTA 升级）——MCP…」 口径核对（记录 D11-deepen-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-004）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-004）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-004）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-004）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-004）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-004）

---

**上一篇**：[量化模型精度/速度取舍——面向LwIP/TCP的操作与验收——抓包/串口命令审批与沙箱](./r05-deepen-003-quantization-tradeoff-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GNSS/NFC/ESP-NOW项目结构化输出稳定性选型指南——模型路由、上下文窗口与长日](./r05-deepen-005-structured-output-model-routing-context.md)
