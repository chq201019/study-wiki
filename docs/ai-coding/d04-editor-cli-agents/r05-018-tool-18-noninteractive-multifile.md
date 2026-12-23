---
title: "OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）"
description: "围绕 OpenHands 的非交互批量与多文件补丁：CI/脚本中无交互运行代理，批量修复网络配置、生成抓包分析报告与多文件补丁，结合 GNSS/NFC/ESP-NOW 外设联调调试给出命令、权限边界、失败回退与可复现验证（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）

「OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）」不假设读者已记住手册细节，因此把对象「OpenHands（GNSS/NFC/ESP-NOW 外设联调场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-018）。本页按非交互批量与多文件补丁组织：验收命令为 `docker run 启动 OpenHands 镜像`，通过标准为「核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 5782 示例：帧长 30 B、CRC16=0x83B6、RSSI -47 dBm、退避 4 s、输入约 502 token/输出约 142 token（示例单价折算 USD 0.000321）。

## 本页信息卡：OpenHands 配置实录…（D04-new-018）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenHands（GNSS/NFC/ESP-NOW 外设联调场景） · 记录 D04-new-018 |
| 主题焦点 | 围绕 OpenHands 的非交互批量与多文件补丁：CI/脚本中无交互运行代理，批量修复网络配置、生成抓包分析报告与多文件补丁，结合 GNSS/NFC/ESP-NOW 外设联调调试给出命令、权限边界… · 记录 D04-new-018 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D04-new-018 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D04-new-018 |
| 主验证命令 | `docker run 启动 OpenHands 镜像` · 记录 D04-new-018 |
| 验收指标 | 核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-018 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D04-new-018 |

## 硬件/网络参数速查：OpenHands 配置实录…（D04-new-018）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D04-new-018） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5782 示例：帧长 30 B、CRC16=0x83B6、RSSI -47 dBm、退避 4 s、输入约 502 token/输出约 142 token（示例单价折算 USD 0.000321） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-018 的版本、链接与复查周期 |

## 核验事实列表（D04-new-018）

- **事实 1：** 工具身份：OpenHands 属于开源自主编码代理平台，厂商 All Hands AI，适用版本 2026-12 当前稳定版（D04-new-018）
- **事实 2：** 计费事实：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本。（D04-new-018）
- **事实 3：** 许可事实：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能。（D04-new-018）
- **事实 4：** 数据条款：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。（D04-new-018）
- **事实 5：** 上下文限制：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建，长任务可压缩。（D04-new-018）
- **事实 6：** 平台与模型：Linux/macOS（Docker）；Web UI 与 CLI；支持任意 LiteLLM 兼容模型（OpenAI/Anthropic/本地等）。（D04-new-018）
- **事实 7：** 命令示例：`docker run 启动 OpenHands 镜像；CLI 使用 openhands 命令；config.toml 配置模型、runtime 与 sandbox 设置。`（D04-new-018）
- **事实 8：** 权限与沙箱：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录。（D04-new-018）
- **事实 9：** 补充能力与网络调试映射：支持多代理协作、GitHub/GitLab 集成、微代理与评测框架；适合需要完整可审计事件流的自托管场景。；本页角度非交互批量与多文件补丁，场景 GNSS/NFC/ESP-NOW 外设联调（D04-new-018）
- **事实 10：** 官方来源：OpenHands 文档 https://docs.all-hands.dev/；核验日期 2026-12-16（D04-new-018）

## 场景拆解与工程边界：OpenHands 配置实录…（D04-new-018）

本页 D04-new-018 的讨论边界限定在 OpenHands（GNSS/NFC/ESP-NOW 外设联调场景）：不做无关 refactor，只围绕非交互批量与多文件补丁收集可验证证据，种子 5782 示例：帧长 30 B、CRC16=0x83B6、RSSI -47 dBm、退避 4 s、输入约 502 token/输出约 142 token（示例单价折算 USD 0.000321）。（记录 S5782-3351/1） 事实依据来自 OpenHands 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…。（记录 S5782-3351/2）

在 D04-new-018 的核查（编号 S5782-3351）中，典型故障现象：NFC 手机读不到标签。复核清单第 D04-new-018 项：日志样例：＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A（编号 S5782-3351）。把以下内容写入 D04-new-018 的复现记录：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime…（S5782-3351）。

执行非交互批量与多文件补丁时注意：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管；最终由 D04-new-018 的清单核验（S5782-3351）。在 GNSS/NFC/ESP-NOW 外设联调任务里，把工具默认权限当最小授权，未审查外发与记录，随后用 D04-new-018/S5782-3351 的记录对照预期。示例值核对行（D04-new-018 / S5782-3351）：30 B、CRC16=0x83B6、-47 dBm、退避 4 s、token 502/142、费用 USD 0.000321。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）」）。（记录 S5782-3351/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 GNSS/NFC/ESP-NOW 外设联调故障先读本页清单避免重复踩坑。（记录 S5782-3351/4）

复核清单第 D04-new-018 项：规则文件/配置与当前版本字段一致（编号 S5782-3351）。从风险控制角度，抓包/日志输出脱敏且不含 token 或密码；在 D04-new-018 中把它写成失败注入或回归用例（S5782-3351）。现场核对项（D04-new-018）：按最小权限配置规则/沙箱并测试越界，同时保留 S5782-3351 的原始输出。本页 D04-new-018 的种子算例（S5782-3351）：帧长 30 B、CRC16=0x83B6、RSSI -47 dBm、退避 4 s、输入约 502 token/输出约 142 token（USD 0.000321）。

D04-new-018 把「OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）」当作可验证工程：对象 OpenHands（GNSS/NFC/ESP-NOW 外设联调场景），方法非交互批量与多文件补丁，预算口径种子 5782 示例：帧长 30 B、CRC16=0x83B6、RSSI -47 dBm、退避 4 s、输入约 502 token/输出约 142 token（示例单价折算 USD 0.000321）。（记录 S5782-3351/5） 对 D04-new-018 的预算口径（S5782-3351）：输入 502 token、输出 142 token、折算 USD 0.000321；伴随 0x83B6/30 B/-47 dBm/4 s 的复算参数。验收以「核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16）」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S5782-3351/6）

对 D04-new-018 而言，工具身份：OpenHands 属于开源自主编码代理平台，厂商 All Hands AI，适用版本 2026-12 当前稳定版（D04-new-018），这是后续判定与回归的依据（S5782-3351）。从风险控制角度，许可事实：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能。（D04-new-018）；在 D04-new-018 中把它写成失败注入或回归用例（S5782-3351）。对 D04-new-018 的验收而言，上下文限制：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建，长任务可压缩。（D04-new-018）；核对通过后登记 S5782-3351。

## 方法要点（8 条）（D04-new-018）

1. **范围与完成定义。** 处理「OpenHands 配置实录：非交互批量与多文件补丁（GNSS/NFC/ESP-NOW）」时先固定完成定义：以 `docker run 启动 OpenHands 镜像` 复跑并满足「核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 OpenHands（GNSS/NFC/ESP-NOW 外设联调场景），不顺手修改无关模块。记录 D04-new-018：对象 OpenHands（GNSS/NFC/ESP-NOW 外设联调场景），方法非交互批量与多文件补丁，验收命令 `docker run 启动 OpenHands 镜像`。
2. **输入证据与上下文。** 把 OpenHands 文档的适用版本、章节与本地 `docker run 启动 OpenHands 镜像` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-18-noninteractive-multifile，来源锚点 OpenHands 文档，算例/预算种子 5782 示例：帧长 30 B、CRC16=0x83B6、RSSI -47 dBm、退避 4 s、输入约 502 token/输出约 142 token（示例单价折算 USD 0.000321）。
3. **事实参数与口径。** 引用官方来源 OpenHands 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D04-new-018：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D04-new-018：先执行 `docker run 启动 OpenHands 镜像` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D04-new-018）：核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D04-new-018）：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime…；次级风险自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 5782 示例：帧长 30 B、CRC16=0x83B6、RSSI -47 dBm、退避 4 s、输入约 502 token/输出约 142 token（示例单价折算 USD 0.000321） 记录。边界记录（D04-new-018）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D04-new-018）：下次重跑 `docker run 启动 OpenHands 镜像`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D04-new-018）

以下命令按 GNSS/NFC/ESP-NOW 外设联调与非交互批量与多文件补丁的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-018）。

```bash
docker run 启动 OpenHands 镜像
CLI 使用 openhands 命令
config.toml 配置模型、runtime 与 sandbox 设置。
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
python3 nmea_checksum.py --port /dev/ttyUSB0
i2cdetect -y 1
# 证据保存与校验：种子 5782 示例：帧长 30 B、CRC16=0x83B6、RSSI -47 dBm、退避 4 s、输入约 502 token/输出约 142 token（示例单价折算 USD 0.000321）
sha256sum evidence_D04-new-018.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-018）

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

## 检查维度对照（D04-new-018）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「OpenHands 配置实录：非交互批量与多文件补丁…」核对：GNSS 无定位 | 天线被遮挡/冷启动时间不足/供电不足 | 串口看 GGA 质量与卫星数 | 室外 2 min 内 quality≥1 且 satellites≥4 |
| 检查维度 2 | 「OpenHands 配置实录：非交互批量与多文件补丁…」核对：NMEA 校验错误 | XOR 校验计算范围或换行处理错误 | 原始字节 + 校验脚本 | 每条句子校验通过率 100% |
| 检查维度 3 | 「OpenHands 配置实录：非交互批量与多文件补丁…」核对：NFC 读不到 | 天线失谐/协议模式不匹配/距离远 | 示波器看 13.56 MHz 载波 + 手机测试 | NTAG 在 2 cm 内稳定识别 |
| 检查维度 4 | 「OpenHands 配置实录：非交互批量与多文件补丁…」核对：核验 OpenHands 官方价格/版本/许可/数据条款… | 是否满足「核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `docker run 启动 OpenHands 镜像` 输出/日志 | 通过 / 需复核（D04-new-018） |
| 检查维度 5 | 「OpenHands 配置实录：非交互批量与多文件补丁…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `docker run 启动 OpenHands 镜像` 输出/日志 | 通过 / 需复核（D04-new-018） |

## 资源与成本口径（D04-new-018）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 502 token / 输出约 142 token | 按示例单价折算 USD 0.000321；种子 5782 示例：帧长 30 B、CRC16=0x83B6、RSSI -47 dBm、退避 4 s、输入约 502 token/输出约 142 token（示例单价折算 USD 0.000321） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -47 dBm，帧长 30 B，CRC16=0x83B6 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-018 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D04-new-018）

- **误区 1：** 把「所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-018）。纠正：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。（记录 D04-new-018）。
- **误区 2：** 未核对版本与来源就引用参数：OpenHands 文档的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D04-new-018）。纠正：GNSS 天线无源/有源馈电不匹配或室内遮挡（记录 D04-new-018）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖自托管时数据留在自有容器与数据库，模型请求发往所选 provider…，必须保留失败输出与 diff（D04-new-018）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-018）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5782 示例：帧长 30 B、CRC16=0x83B6、RSSI -47 dBm、退避 4 s、输入约 502 token/输出约 142 token（示例单价折算 USD 0.000321） 仅作口径说明，上板需仪器与环境记录（D04-new-018）。纠正：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime…（记录 D04-new-018）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-018）。纠正：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。（记录 D04-new-018）。

## 签字前检查（D04-new-018）

- [ ] 核验 OpenHands 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-018）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-018）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-018）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-018）
- [ ] 命令可复制复跑并记录退出码（D04-new-018）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-018）
- [ ] 已保存 `docker run 启动 OpenHands 镜像` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-018）
- [ ] 已核对 OpenHands 文档的适用版本/章节并标注来源（D04-new-018）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-018）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-018）

## 参考与互链（D04-new-018）

- 配套深化页：[r05-deepen-018-tool-18-noninteractive-multifile-mcp-perm.md](r05-deepen-018-tool-18-noninteractive-multifile-mcp-perm.md)
- 同模块关联：[r05-002-tool-02-permission-sandbox.md](r05-002-tool-02-permission-sandbox.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 来源与口径核对（D04-new-018）

以下来源用于「OpenHands 配置实录：非交互批量与多文件补丁（GNSS…」 口径核对（记录 D04-new-018），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-018）
- OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-018）
- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-018）
- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-018）

---

**上一篇**：[权限审批与网络沙箱手册：Goose × 串口 AT 模组与 UART 日志排错](./r05-017-tool-17-permission-sandbox.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[在BLE GATT/GAP 连接与通知调试中核验 Devin 的Hooks 门禁与失败阻断](./r05-019-tool-19-hooks-gates.md)
