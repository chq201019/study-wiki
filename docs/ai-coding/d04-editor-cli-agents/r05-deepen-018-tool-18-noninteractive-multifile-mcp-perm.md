---
title: "深化：OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕「OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）」补充 GNSS/NFC/ESP-NOW 外设联调失败回退、跨工具同任务差异与团队策略审计（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r05-018-tool-18-noninteractive-multifile.md"
fact_card: true
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）——MCP 工具权限与数据外发

「深化：OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「OpenHands（GNSS/NFC/ESP-NOW 外设联调场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-deepen-018）。本页按 MCP 工具权限与数据外发组织：验收命令为 `docker run 启动 OpenHands 镜像`，通过标准为「核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 5795 示例：帧长 43 B、CRC16=0xB1B3、RSSI -60 dBm、退避 1 s、输入约 515 token/输出约 155 token（示例单价折算 USD 0.00034）。

## 本页信息卡：深化：OpenHands 配置实录…（D04-deepen-018）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenHands（GNSS/NFC/ESP-NOW 外设联调场景） · 记录 D04-deepen-018 |
| 主题焦点 | MCP 工具权限与数据外发：围绕「OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）」补充 GNSS/NFC/ESP-NOW 外设联调失败回退、跨工具同任务差异与团队策略审计 · 记录 D04-deepen-018 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D04-deepen-018 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D04-deepen-018 |
| 主验证命令 | `docker run 启动 OpenHands 镜像` · 记录 D04-deepen-018 |
| 验收指标 | 核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-deepen-018 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D04-deepen-018 |

## 故障现象与参数对照：深化：OpenHands 配置实录…（D04-deepen-018）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D04-deepen-018） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5795 示例：帧长 43 B、CRC16=0xB1B3、RSSI -60 dBm、退避 1 s、输入约 515 token/输出约 155 token（示例单价折算 USD 0.00034） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-deepen-018 的版本、链接与复查周期 |

## 数据与来源事实（D04-deepen-018）

- **事实 1：** 工具身份：OpenHands 属于开源自主编码代理平台，厂商 All Hands AI，适用版本 2026-12 当前稳定版（D04-deepen-018）
- **事实 2：** 计费事实：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本。（D04-deepen-018）
- **事实 3：** 许可事实：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能。（D04-deepen-018）
- **事实 4：** 数据条款：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。（D04-deepen-018）
- **事实 5：** 上下文限制：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建，长任务可压缩。（D04-deepen-018）
- **事实 6：** 平台与模型：Linux/macOS（Docker）；Web UI 与 CLI；支持任意 LiteLLM 兼容模型（OpenAI/Anthropic/本地等）。（D04-deepen-018）
- **事实 7：** 命令示例：`docker run 启动 OpenHands 镜像；CLI 使用 openhands 命令；config.toml 配置模型、runtime 与 sandbox 设置。`（D04-deepen-018）
- **事实 8：** 权限与沙箱：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录。（D04-deepen-018）
- **事实 9：** 补充能力与网络调试映射：支持多代理协作、GitHub/GitLab 集成、微代理与评测框架；适合需要完整可审计事件流的自托管场景。；本页角度 MCP 工具权限与数据外发，场景 GNSS/NFC/ESP-NOW 外设联调（D04-deepen-018）
- **事实 10：** 官方来源：OpenHands 文档 https://docs.all-hands.dev/；核验日期 2026-12-16（D04-deepen-018）

## 场景说明与限制条件：深化：OpenHands 配置实录…（D04-deepen-018）

「深化：OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）——MCP…」是 D04-deepen-018 的核心记录：对象 OpenHands（GNSS/NFC/ESP-NOW 外设联调场景），方法 MCP 工具权限与数据外发，所有数值均标注来源/测试条件，种子 5795 示例：帧长 43 B、CRC16=0xB1B3、RSSI -60 dBm、退避 1 s、输入约 515 token/输出约 155 token（示例单价折算 USD 0.00034）。（记录 S5795-4425/1） 如果 OpenHands 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S5795-4425/2）

把以下内容写入 D04-deepen-018 的复现记录：按最小权限配置规则/沙箱并测试越界（S5795-4425）。在 D04-deepen-018 的证据表中补一行：工具身份：OpenHands 属于开源自主编码代理平台，厂商 All Hands AI，适用版本 2026-12 当前稳定版（D04-deepen-018）（编号 S5795-4425）。对 D04-deepen-018 而言，许可事实：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能。（D04-deepen-018），这是后续判定与回归的依据（S5795-4425）。

执行 MCP 工具权限与数据外发时注意：数据条款：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。（D04-deepen-018）；最终由 D04-deepen-018 的清单核验（S5795-4425）。在 GNSS/NFC/ESP-NOW 外设联调任务里，平台与模型：Linux/macOS（Docker）；Web UI 与 CLI；支持任意 LiteLLM 兼容模型（OpenAI/Anthropic/本地等）。（D04-deepen-018），随后用 D04-deepen-018/S5795-4425 的记录对照预期。本页 S5795-4425 复算样例：0xB1B3（CRC16）、43 B 载荷、-60 dBm、1 s、515/155 token、USD 0.00034，记录于 D04-deepen-018。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「深化：OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）——MCP 工具权限与数据外发」）。（记录 S5795-4425/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 GNSS/NFC/ESP-NOW 外设联调故障先读本页清单避免重复踩坑。（记录 S5795-4425/4）

检查 D04-deepen-018 时不要漏掉：权限与沙箱：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录。（D04-deepen-018）；把它对应到编号 S5795-4425 的命令输出。在执行记录中补充：官方来源：OpenHands 文档 https://docs.all-hands.dev/；核验日期 2026-12-16（D04-deepen-018），并由 D04-deepen-018 的验收清单核对（S5795-4425）。现场记录要点：NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06；ESP-NOW 回调 esp_now_recv_cb_t；填写时附上 D04-deepen-018 与编号 S5795-4425。示例值核对行（D04-deepen-018 / S5795-4425）：43 B、CRC16=0xB1B3、-60 dBm、退避 1 s、token 515/155、费用 USD 0.00034。

把「深化：OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）——MCP…」当作一次可复跑的小工程（D04-deepen-018）：对象 OpenHands（GNSS/NFC/ESP-NOW 外设联调场景），关键约束 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…，并用 MCP 工具权限与数据外发固定变量。（记录 S5795-4425/5） 记录 D04-deepen-018/S5795-4425 的示例参数：43 B 帧、0xB1B3 校验、-60 dBm、1 s 退避、515/155 token（USD 0.00034）。本页算例/预算口径：种子 5795 示例：帧长 43 B、CRC16=0xB1B3、RSSI -60 dBm、退避 1 s、输入约 515 token/输出约 155 token（示例单价折算 USD 0.00034）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S5795-4425/6）

把以下内容写入 D04-deepen-018 的复现记录：GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端（S5795-4425）。结合 MCP 工具权限与数据外发，典型故障现象：NMEA 校验和错误被丢弃；若与预期不符，按 S5795-4425 回到原始证据定位（D04-deepen-018）。将日志样例：＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 列为 D04-deepen-018 的必填证据（编号 S5795-4425）。

## 核心操作要点（8 条）（D04-deepen-018）

1. **范围与完成定义。** 「深化：OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）——MCP…」的第一约束是边界：对象 OpenHands（GNSS/NFC/ESP-NOW 外设联调场景），方法 MCP 工具权限与数据外发，禁止把示例值当实测，任何范围外优化另立任务。记录 D04-deepen-018：对象 OpenHands（GNSS/NFC/ESP-NOW 外设联调场景），方法 MCP 工具权限与数据外发，验收命令 `docker run 启动 OpenHands 镜像`。
2. **输入证据与上下文。** 把 OpenHands 文档的适用版本、章节与本地 `docker run 启动 OpenHands 镜像` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-18-noninteractive-multifile-mcp-perm，来源锚点 OpenHands 文档，算例/预算种子 5795 示例：帧长 43 B、CRC16=0xB1B3、RSSI -60 dBm、退避 1 s、输入约 515 token/输出约 155 token（示例单价折算 USD 0.00034）。
3. **事实参数与口径。** 引用官方来源 OpenHands 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D04-deepen-018：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `docker run 启动 OpenHands 镜像` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D04-deepen-018：先执行 `docker run 启动 OpenHands 镜像` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `docker run 启动 OpenHands 镜像` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D04-deepen-018）：核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime…；次级风险：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。两者都应写成反例/失败注入并加入回归集。反例记录（D04-deepen-018）：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime…；次级风险自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D04-deepen-018）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D04-deepen-018）：下次重跑 `docker run 启动 OpenHands 镜像`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D04-deepen-018）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与 MCP 工具权限与数据外发的路径改写后执行，输出与版本需保存到证据目录（记录 D04-deepen-018）（补充：见「深化：OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）——MCP 工具权限与数据外发」）。

```bash
docker run 启动 OpenHands 镜像
CLI 使用 openhands 命令
config.toml 配置模型、runtime 与 sandbox 设置。
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
i2cdetect -y 1
# 证据保存与校验：种子 5795 示例：帧长 43 B、CRC16=0xB1B3、RSSI -60 dBm、退避 1 s、输入约 515 token/输出约 155 token（示例单价折算 USD 0.00034）
sha256sum evidence_D04-deepen-018.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-deepen-018）

```json
{
  "tool": "OpenHands",
  "version": "2026-12 当前稳定版",
  "aspect": "非交互批量与多文件补丁",
  "price_reviewed_at": "2026-12-16",
  "permission": "所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录。",
  "data_terms": "自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。",
  "limit": "代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建，长任务可压缩。"
}
```

## 判定矩阵与证据（D04-deepen-018）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：OpenHands 配置实录…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「深化：OpenHands 配置实录…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「深化：OpenHands 配置实录…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「深化：OpenHands 配置实录…」核对：核验 OpenHands 官方价格/版本/许可/数据条款… | 是否满足「核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `docker run 启动 OpenHands 镜像` 输出/日志 | 通过 / 需复核（D04-deepen-018） |
| 检查维度 5 | 「深化：OpenHands 配置实录…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `docker run 启动 OpenHands 镜像` 输出/日志 | 通过 / 需复核（D04-deepen-018） |

## 时间窗口与预算（D04-deepen-018）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 515 token / 输出约 155 token | 按示例单价折算 USD 0.00034；种子 5795 示例：帧长 43 B、CRC16=0xB1B3、RSSI -60 dBm、退避 1 s、输入约 515 token/输出约 155 token（示例单价折算 USD 0.00034） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -60 dBm，帧长 43 B，CRC16=0xB1B3 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-deepen-018 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D04-deepen-018）

- **误区 1：** 把「所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-deepen-018）。纠正：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。（记录 D04-deepen-018）。
- **误区 2：** 未核对版本与来源就引用参数：OpenHands 文档的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D04-deepen-018）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D04-deepen-018）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖自托管时数据留在自有容器与数据库，模型请求发往所选 provider…，必须保留失败输出与 diff（D04-deepen-018）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-deepen-018）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5795 示例：帧长 43 B、CRC16=0xB1B3、RSSI -60 dBm、退避 1 s、输入约 515 token/输出约 155 token（示例单价折算 USD 0.00034） 仅作口径说明，上板需仪器与环境记录（D04-deepen-018）。纠正：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime…（记录 D04-deepen-018）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-deepen-018）。纠正：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。（记录 D04-deepen-018）。

## 验收核对表（D04-deepen-018）

- [ ] 核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16）（D04-deepen-018）
- [ ] 规则文件/配置与当前版本字段一致（D04-deepen-018）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-deepen-018）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-deepen-018）
- [ ] 命令可复制复跑并记录退出码（D04-deepen-018）
- [ ] 团队席位/预算/退出迁移有记录（D04-deepen-018）
- [ ] 已保存 `docker run 启动 OpenHands 镜像` 的原始输出、退出码与版本/日期（2026-12-16）（D04-deepen-018）
- [ ] 已核对 OpenHands 文档的适用版本/章节并标注来源（D04-deepen-018）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-deepen-018）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-deepen-018）

## 关联阅读（D04-deepen-018）

- 基础页：[r05-018-tool-18-noninteractive-multifile.md](r05-018-tool-18-noninteractive-multifile.md)
- 同模块关联：[r05-deepen-005-tool-05-team-cost-exit-capture-perm.md](r05-deepen-005-tool-05-team-cost-exit-capture-perm.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 来源与口径核对（D04-deepen-018）

以下来源用于「深化：OpenHands 配置实录：非交互批量与多文件补丁…」 口径核对（记录 D04-deepen-018），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-018）
- OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-018）
- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-018）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-018）

---

**上一篇**：[权限审批与网络沙箱手册：Goose × 串口 AT 模组与 UART 日志排错——抓包/串](./r05-deepen-017-tool-17-permission-sandbox-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[在BLE GATT/GAP 连接与通知调试中核验 Devin 的Hooks 门禁与失败阻断](./r05-deepen-019-tool-19-hooks-gates-routing-context.md)
