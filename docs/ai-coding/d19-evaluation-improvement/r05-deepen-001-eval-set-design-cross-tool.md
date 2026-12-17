---
title: "深化：评测集设计：以太网 PHY R05 实战——跨工具同任务对照"
description: "跨工具同任务对照：围绕「评测集设计：以太网 PHY R05 实战」补充 以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r05", "评测与持续改进", "深化", "r05-独立深化", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R05
base_page: "d19-evaluation-improvement/r05-001-eval-set-design.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：评测集设计：以太网 PHY R05 实战——跨工具同任务对照

「深化：评测集设计：以太网 PHY R05 实战——跨工具同任务对照」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-deepen-001）。 本页按 跨工具同任务对照 组织：验收命令为 `python3 tools/eval_set_check.py eval/network.json`，通过标准为「分层/数量达标」，核验日期 2026-12-16；算例口径 种子 9308 示例：帧长 76 B、CRC16=0x9F9C、RSSI -53 dBm、退避 8 s、输入约 1228 token/输出约 308 token（示例单价折算 USD 0.000738）。

## 输入与约束锚点：深化：评测集设计：以太网 PHY R05…（D19-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D19-deepen-001 |
| 主题焦点 | 跨工具同任务对照：围绕「评测集设计：以太网 PHY R05 实战」补充 以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-001 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D19-deepen-001 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D19-deepen-001 |
| 主验证命令 | `python3 tools/eval_set_check.py eval/network.json` · 记录 D19-deepen-001 |
| 验收指标 | 分层/数量达标 · 记录 D19-deepen-001 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D19-deepen-001 |

## 硬件/网络参数速查：深化：评测集设计：以太网 PHY R05…（D19-deepen-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象 以太网 PHY（D19-deepen-001） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9308 示例：帧长 76 B、CRC16=0x9F9C、RSSI -53 dBm、退避 8 s、输入约 1228 token/输出约 308 token（示例单价折算 USD 0.000738） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-deepen-001 的版本、链接与复查周期 |

## 具体事实（10 项）（D19-deepen-001）

- **事实 1：** 样本分层：协议（Wi-Fi/BLE/MQTT/CoAP/LwIP）、任务（定位/修复/解释/生成测试）、难度与是否含陷阱。（D19-deepen-001）
- **事实 2：** 每样本含输入证据、标准答案/根因、可接受范围与证据引用要求，避免单一字符串匹配。（D19-deepen-001）
- **事实 3：** 包含负面样本（无答案/信息不足）检验拒答与追问。（D19-deepen-001）
- **事实 4：** 固定版本与种子，新增故障样本按流程纳入并标来源。（D19-deepen-001）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D19-deepen-001）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D19-deepen-001）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D19-deepen-001）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D19-deepen-001）
- **事实 9：** 为网络调试/协议开发场景设计可复现评测集与评分标准：本页采用 以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D19-deepen-001）
- **事实 10：** 种子 9308 示例：帧长 76 B、CRC16=0x9F9C、RSSI -53 dBm、退避 8 s、输入约 1228 token/输出约 308 token（示例单价折算 USD 0.000738）（D19-deepen-001）

## 问题背景与适用边界：深化：评测集设计：以太网 PHY R05…（D19-deepen-001）

「深化：评测集设计：以太网 PHY R05 实战——跨工具同任务对照」是 D19-deepen-001 的核心记录：对象 以太网 PHY/RJ45 链路与 RMII，方法 跨工具同任务对照，所有数值均标注来源/测试条件，种子 9308 示例：帧长 76 B、CRC16=0x9F9C、RSSI -53 dBm、退避 8 s、输入约 1228 token/输出约 308 token（示例单价折算 USD 0.000738）。（记录 S9308-2780/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S9308-2780/2）

现场记录要点：包含负面样本（无答案/信息不足）检验拒答与追问。（D19-deepen-001）；填写时附上 D19-deepen-001 与编号 S9308-2780。 把以下内容写入 D19-deepen-001 的复现记录：RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D19-deepen-001）（S9308-2780）。 复核 D19-deepen-001 时逐字确认：PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D19-deepen-001）（S9308-2780）。

从 以太网 PHY/RJ45 链路与 RMII 的观测点出发，以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节（补充：见「深化：评测集设计：以太网 PHY R05 实战——跨工具同任务对照」）。（D19-deepen-001）；D19-deepen-001 的复跑结果记入 S9308-2780。 针对 跨工具同任务对照 的落地：种子 9308 示例：帧长 76 B、CRC16=0x9F9C、RSSI -53 dBm、退避 8 s、输入约 1228 token/输出约 308 token（示例单价折算 USD 0.000738）（D19-deepen-001）；把 D19-deepen-001 的判定结果写入 S9308-2780。 本页 D19-deepen-001 的种子算例（S9308-2780）：帧长 76 B、CRC16=0x9F9C、RSSI -53 dBm、退避 8 s、输入约 1228 token/输出约 308 token（USD 0.000738）。

操作时先读 ESP-IDF Ethernet 文档 的版本与章节，再对照本地 `python3 tools/eval_set_check.py eval/network.json` 输出；若结果不符，回到 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 检查配置差异（补充：见「深化：评测集设计：以太网 PHY R05 实战——跨工具同任务对照」）。（记录 S9308-2780/3） 本页 D19-deepen-001 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S9308-2780/4）

现场核对项（D19-deepen-001）：BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05，同时保留 S9308-2780 的原始输出。 针对 跨工具同任务对照 的落地：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3；把 D19-deepen-001 的判定结果写入 S9308-2780。 复核 D19-deepen-001 时逐字确认：典型故障现象：link up 但 ping 不通（S9308-2780）。 记录 D19-deepen-001/S9308-2780 的示例参数：76 B 帧、0x9F9C 校验、-53 dBm、8 s 退避、1228/308 token（USD 0.000738）。

本页 D19-deepen-001 的讨论边界限定在 以太网 PHY/RJ45 链路与 RMII：不做无关 refactor，只围绕 跨工具同任务对照 收集可验证证据，种子 9308 示例：帧长 76 B、CRC16=0x9F9C、RSSI -53 dBm、退避 8 s、输入约 1228 token/输出约 308 token（示例单价折算 USD 0.000738）。（记录 S9308-2780/5） 编号 S9308-2780（D19-deepen-001）的算例条件：CRC16=0x9F9C，帧长 76 B，信号 -53 dBm，重试退避 8 s，预算 1228+308 token（USD 0.000738）。 记录 D19-deepen-001 的下一步：按 `python3 tools/eval_set_check.py eval/network.json` 复跑并保存输出；若仍失败，把 样本泄露到提示/训练 写成最小反例。（记录 S9308-2780/6）

本页证据要求写明：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full，并据此记录 S9308-2780。 在执行记录中补充：日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d，并由 D19-deepen-001 的验收清单核对（S9308-2780）。 现场核对项（D19-deepen-001）：采集真实日志/抓包并标注根因与证据，同时保留 S9308-2780 的原始输出。

## 关键要点（8 条）（D19-deepen-001）

1. **范围与完成定义。** 「深化：评测集设计：以太网 PHY R05 实战——跨工具同任务对照」的第一约束是边界：对象 以太网 PHY/RJ45 链路与 RMII，方法 跨工具同任务对照，禁止把示例值当实测，任何范围外优化另立任务。 记录 D19-deepen-001：对象 以太网 PHY/RJ45 链路与 RMII，方法 跨工具同任务对照，验收命令 `python3 tools/eval_set_check.py eval/network.json`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 eval-set-design-cross-tool，来源锚点 ESP-IDF Ethernet 文档，算例/预算 种子 9308 示例：帧长 76 B、CRC16=0x9F9C、RSSI -53 dBm、退避 8 s、输入约 1228 token/输出约 308 token（示例单价折算 USD 0.000738）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Ethernet 文档 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D19-deepen-001：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。 步骤记录 D19-deepen-001：先执行 `python3 tools/eval_set_check.py eval/network.json` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 分层/数量达标 与异常路径；保留 `python3 tools/eval_set_check.py eval/network.json` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D19-deepen-001）：分层/数量达标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D19-deepen-001）：样本泄露到提示/训练；次级风险 标准答案主观模糊。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D19-deepen-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/eval_set_check.py eval/network.json` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D19-deepen-001）：下次重跑 `python3 tools/eval_set_check.py eval/network.json`，更新来源日期与遗留项清单。

## 可执行示例与模板（D19-deepen-001）

以下命令按 以太网 PHY/RJ45 链路与 RMII 与 跨工具同任务对照 的路径改写后执行，输出与版本需保存到证据目录（记录 D19-deepen-001）（补充：见「深化：评测集设计：以太网 PHY R05 实战——跨工具同任务对照」）。

```bash
python3 tools/eval_set_check.py eval/network.json
python3 tools/eval_run.py --suite eval/network.json --model baseline
git log -1 -- eval/network.json
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 9308 示例：帧长 76 B、CRC16=0x9F9C、RSSI -53 dBm、退避 8 s、输入约 1228 token/输出约 308 token（示例单价折算 USD 0.000738）
sha256sum evidence_D19-deepen-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-deepen-001）

```json
{
  "topic": "eval-set-design",
  "domain": "eth-phy",
  "steps": [
    "定义维度与样本配额（≥30）。",
    "采集真实日志/抓包并标注根因与证据。"
  ],
  "checks": [
    "分层/数量达标",
    "答案含根因+证据",
    "负面样本在列"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D19-deepen-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：评测集设计：以太网 PHY R05…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：评测集设计：以太网 PHY R05…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：评测集设计：以太网 PHY R05…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：评测集设计：以太网 PHY R05…」核对：分层/数量达标 | 是否满足「分层/数量达标」 | 命令 `python3 tools/eval_set_check.py eval… | 通过 / 需复核（D19-deepen-001） |
| 检查维度 5 | 「深化：评测集设计：以太网 PHY R05…」核对：答案含根因+证据 | 是否满足「答案含根因+证据」 | 命令 `python3 tools/eval_set_check.py eval… | 通过 / 需复核（D19-deepen-001） |

## 预算、重试与时间口径（D19-deepen-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1228 token / 输出约 308 token | 按示例单价折算 USD 0.000738；种子 9308 示例：帧长 76 B、CRC16=0x9F9C、RSSI -53 dBm、退避 8 s、输入约 1228 token/输出约 308 token（示例单价折算 USD 0.000738） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -53 dBm，帧长 76 B，CRC16=0x9F9C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-deepen-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D19-deepen-001）

- **误区 1：** 把「样本泄露到提示/训练」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-deepen-001）。 纠正：标准答案主观模糊（记录 D19-deepen-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档 的适用版本/章节需与 以太网 PHY/RJ45 链路与 RMII 匹配（D19-deepen-001）。 纠正：只覆盖简单题（记录 D19-deepen-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 标准答案主观模糊，必须保留失败输出与 diff（D19-deepen-001）。 纠正：无负面样本（记录 D19-deepen-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9308 示例：帧长 76 B、CRC16=0x9F9C、RSSI -53 dBm、退避 8 s、输入约 1228 token/输出约 308 token（示例单价折算 USD 0.000738） 仅作口径说明，上板需仪器与环境记录（D19-deepen-001）。 纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D19-deepen-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-deepen-001）。 纠正：PHY 地址 strap 冲突（记录 D19-deepen-001）。

## 验收检查清单（D19-deepen-001）

- [ ] 分层/数量达标（D19-deepen-001）
- [ ] 答案含根因+证据（D19-deepen-001）
- [ ] 负面样本在列（D19-deepen-001）
- [ ] 版本化可复现（D19-deepen-001）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D19-deepen-001）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D19-deepen-001）
- [ ] 已保存 `python3 tools/eval_set_check.py eval/network.json` 的原始输出、退出码与版本/日期（2026-12-16）（D19-deepen-001）
- [ ] 已核对 ESP-IDF Ethernet 文档 的适用版本/章节并标注来源（D19-deepen-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-deepen-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-deepen-001）

## 关联阅读（D19-deepen-001）

- R05 基础页：[r05-001-eval-set-design.md](r05-001-eval-set-design.md)
- 同模块关联：[r05-deepen-006-eval-regression-egress-offline.md](r05-deepen-006-eval-regression-egress-offline.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 来源与核验日期（D19-deepen-001）

以下来源用于「深化：评测集设计：以太网 PHY R05…」R05 口径核对（记录 D19-deepen-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-001）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-001）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-001）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-001）
