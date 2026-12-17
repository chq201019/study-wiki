---
title: "评测集设计：以太网 PHY R05 实战"
description: "为网络调试/协议开发场景设计可复现评测集与评分标准；结合 以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r05", "评测与持续改进", "新写", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 评测集设计：以太网 PHY R05 实战

「评测集设计：以太网 PHY R05 实战」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-new-001）。 本页按 评测集设计 组织：验收命令为 `python3 tools/eval_set_check.py eval/network.json`，通过标准为「分层/数量达标」，核验日期 2026-12-16；算例口径 种子 9295 示例：帧长 63 B、CRC16=0x719F、RSSI -40 dBm、退避 1 s、输入约 1215 token/输出约 295 token（示例单价折算 USD 0.000718）。

## 事实速查与参数表：评测集设计：以太网 PHY R05 实战（D19-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D19-new-001 |
| 主题焦点 | 为网络调试/协议开发场景设计可复现评测集与评分标准；结合 以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) /… · 记录 D19-new-001 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D19-new-001 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D19-new-001 |
| 主验证命令 | `python3 tools/eval_set_check.py eval/network.json` · 记录 D19-new-001 |
| 验收指标 | 分层/数量达标 · 记录 D19-new-001 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D19-new-001 |

## 关键字段与命令速查表：评测集设计：以太网 PHY R05 实战（D19-new-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象 以太网 PHY（D19-new-001） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9295 示例：帧长 63 B、CRC16=0x719F、RSSI -40 dBm、退避 1 s、输入约 1215 token/输出约 295 token（示例单价折算 USD 0.000718） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-new-001 的版本、链接与复查周期 |

## 具体事实（10 项）（D19-new-001）

- **事实 1：** 样本分层：协议（Wi-Fi/BLE/MQTT/CoAP/LwIP）、任务（定位/修复/解释/生成测试）、难度与是否含陷阱。（D19-new-001）
- **事实 2：** 每样本含输入证据、标准答案/根因、可接受范围与证据引用要求，避免单一字符串匹配。（D19-new-001）
- **事实 3：** 包含负面样本（无答案/信息不足）检验拒答与追问。（D19-new-001）
- **事实 4：** 固定版本与种子，新增故障样本按流程纳入并标来源。（D19-new-001）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D19-new-001）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D19-new-001）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D19-new-001）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D19-new-001）
- **事实 9：** 为网络调试/协议开发场景设计可复现评测集与评分标准：本页采用 以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D19-new-001）
- **事实 10：** 种子 9295 示例：帧长 63 B、CRC16=0x719F、RSSI -40 dBm、退避 1 s、输入约 1215 token/输出约 295 token（示例单价折算 USD 0.000718）（D19-new-001）

## 适用场景与风险边界：评测集设计：以太网 PHY R05 实战（D19-new-001）

D19-new-001 把「评测集设计：以太网 PHY R05 实战」当作可验证工程：对象 以太网 PHY/RJ45 链路与 RMII，方法 评测集设计，预算口径 种子 9295 示例：帧长 63 B、CRC16=0x719F、RSSI -40 dBm、退避 1 s、输入约 1215 token/输出约 295 token（示例单价折算 USD 0.000718）。（记录 S9295-5087/1） 风险前置检查：样本泄露到提示/训练；同时避免 标准答案主观模糊。两项都要写成失败注入或回归用例（补充：见「评测集设计：以太网 PHY R05 实战」）。（记录 S9295-5087/2）

复核 D19-new-001 时逐字确认：BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05（S9295-5087）。 在 D19-new-001 的核查（编号 S9295-5087）中，STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3。 具体到 D19-new-001：典型故障现象：link up 但 ping 不通。

面向 以太网 PHY/RJ45 链路与 RMII，典型故障现象：高速丢包/CRC 错误增长；若偏差超阈值，按 D19-new-001 的步骤回退（S9295-5087）。 把上述事实落到 以太网 PHY/RJ45 链路与 RMII 场景：日志样例：E (3400) eth: phy read timeout addr=0，最终以 `python3 tools/eval_set_check.py eval/network.json` 输出复核（D19-new-001 / S9295-5087）。 本页 S9295-5087 复算样例：0x719F（CRC16）、63 B 载荷、-40 dBm、1 s、1215/295 token、USD 0.000718，记录于 D19-new-001。

关键参数包括 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，寄存器/协议字段涉及 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「评测集设计：以太网 PHY R05 实战」）。（记录 S9295-5087/3） 完成后把本页 D19-new-001 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S9295-5087/4）

对 D19-new-001 而言，定义维度与样本配额（≥30），这是后续判定与回归的依据（S9295-5087）。 在 以太网 PHY/RJ45 链路与 RMII 任务里，样本分层：协议（Wi-Fi/BLE/MQTT/CoAP/LwIP）、任务（定位/修复/解释/生成测试）、难度与是否含陷阱。（D19-new-001），随后用 D19-new-001/S9295-5087 的记录对照预期（补充：见「评测集设计：以太网 PHY R05 实战」）。 把以下内容写入 D19-new-001 的复现记录：包含负面样本（无答案/信息不足）检验拒答与追问。（D19-new-001）（S9295-5087）。 记录 D19-new-001/S9295-5087 的示例参数：63 B 帧、0x719F 校验、-40 dBm、1 s 退避、1215/295 token（USD 0.000718）。

本页 D19-new-001 处理「评测集设计：以太网 PHY R05 实战」，对象锁定为 以太网 PHY/RJ45 链路与 RMII，方法以 评测集设计 为主线，先固定 种子 9295 示例：帧长 63 B、CRC16=0x719F、RSSI -40 dBm、退避 1 s、输入约 1215 token/输出约 295 token（示例单价折算 USD 0.000718）。（记录 S9295-5087/5） 记录 D19-new-001/S9295-5087 的示例参数：63 B 帧、0x719F 校验、-40 dBm、1 s 退避、1215/295 token（USD 0.000718）。 最终交付包含：证据包、命令记录、种子 9295 示例：帧长 63 B、CRC16=0x719F、RSSI -40 dBm、退避 1 s、输入约 1215 token/输出约 295 token（示例单价折算 USD 0.000718） 的预算说明、风险清单与验收签字。（记录 S9295-5087/6）

对 D19-new-001 而言，RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D19-new-001），这是后续判定与回归的依据（S9295-5087）。 在 以太网 PHY/RJ45 链路与 RMII 任务里，PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D19-new-001），随后用 D19-new-001/S9295-5087 的记录对照预期（补充：见「评测集设计：以太网 PHY R05 实战」）。 围绕 D19-new-001，为网络调试/协议开发场景设计可复现评测集与评分标准：本页采用 以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D19-new-001）；该条对应记录编号 S9295-5087。

## 操作要点（8 条）（D19-new-001）

1. **范围与完成定义。** 「评测集设计：以太网 PHY R05 实战」的第一约束是边界：对象 以太网 PHY/RJ45 链路与 RMII，方法 评测集设计，禁止把示例值当实测，任何范围外优化另立任务。 记录 D19-new-001：对象 以太网 PHY/RJ45 链路与 RMII，方法 评测集设计，验收命令 `python3 tools/eval_set_check.py eval/network.json`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 eval-set-design，来源锚点 ESP-IDF Ethernet 文档，算例/预算 种子 9295 示例：帧长 63 B、CRC16=0x719F、RSSI -40 dBm、退避 1 s、输入约 1215 token/输出约 295 token（示例单价折算 USD 0.000718）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Ethernet 文档 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D19-new-001：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/eval_set_check.py eval/network.json` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D19-new-001：先执行 `python3 tools/eval_set_check.py eval/network.json` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D19-new-001）：分层/数量达标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D19-new-001）：样本泄露到提示/训练；次级风险 标准答案主观模糊。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按 种子 9295 示例：帧长 63 B、CRC16=0x719F、RSSI -40 dBm、退避 1 s、输入约 1215 token/输出约 295 token（示例单价折算 USD 0.000718） 记录。 边界记录（D19-new-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D19-new-001）：下次重跑 `python3 tools/eval_set_check.py eval/network.json`，更新来源日期与遗留项清单。

## 可执行示例与模板（D19-new-001）

以下命令按 以太网 PHY/RJ45 链路与 RMII 与 评测集设计 的路径改写后执行，输出与版本需保存到证据目录（记录 D19-new-001）（补充：见「评测集设计：以太网 PHY R05 实战」）。

```bash
python3 tools/eval_set_check.py eval/network.json
python3 tools/eval_run.py --suite eval/network.json --model baseline
git log -1 -- eval/network.json
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 9295 示例：帧长 63 B、CRC16=0x719F、RSSI -40 dBm、退避 1 s、输入约 1215 token/输出约 295 token（示例单价折算 USD 0.000718）
sha256sum evidence_D19-new-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-new-001）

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

## 记录与判定表（D19-new-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「评测集设计：以太网 PHY R05 实战」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「评测集设计：以太网 PHY R05 实战」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「评测集设计：以太网 PHY R05 实战」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「评测集设计：以太网 PHY R05 实战」核对：分层/数量达标 | 是否满足「分层/数量达标」 | 命令 `python3 tools/eval_set_check.py eval… | 通过 / 需复核（D19-new-001） |
| 检查维度 5 | 「评测集设计：以太网 PHY R05 实战」核对：答案含根因+证据 | 是否满足「答案含根因+证据」 | 命令 `python3 tools/eval_set_check.py eval… | 通过 / 需复核（D19-new-001） |

## 预算、重试与时间口径（D19-new-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1215 token / 输出约 295 token | 按示例单价折算 USD 0.000718；种子 9295 示例：帧长 63 B、CRC16=0x719F、RSSI -40 dBm、退避 1 s、输入约 1215 token/输出约 295 token（示例单价折算 USD 0.000718） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -40 dBm，帧长 63 B，CRC16=0x719F | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-new-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D19-new-001）

- **误区 1：** 把「样本泄露到提示/训练」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-new-001）。 纠正：标准答案主观模糊（记录 D19-new-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档 的适用版本/章节需与 以太网 PHY/RJ45 链路与 RMII 匹配（D19-new-001）。 纠正：只覆盖简单题（记录 D19-new-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 标准答案主观模糊，必须保留失败输出与 diff（D19-new-001）。 纠正：无负面样本（记录 D19-new-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9295 示例：帧长 63 B、CRC16=0x719F、RSSI -40 dBm、退避 1 s、输入约 1215 token/输出约 295 token（示例单价折算 USD 0.000718） 仅作口径说明，上板需仪器与环境记录（D19-new-001）。 纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D19-new-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-new-001）。 纠正：PHY 地址 strap 冲突（记录 D19-new-001）。

## 签字前检查（D19-new-001）

- [ ] 分层/数量达标（D19-new-001）
- [ ] 答案含根因+证据（D19-new-001）
- [ ] 负面样本在列（D19-new-001）
- [ ] 版本化可复现（D19-new-001）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D19-new-001）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D19-new-001）
- [ ] 已保存 `python3 tools/eval_set_check.py eval/network.json` 的原始输出、退出码与版本/日期（2026-12-16）（D19-new-001）
- [ ] 已核对 ESP-IDF Ethernet 文档 的适用版本/章节并标注来源（D19-new-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-new-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-new-001）

## 关联阅读（D19-new-001）

- R05 配套深化页：[r05-deepen-001-eval-set-design-cross-tool.md](r05-deepen-001-eval-set-design-cross-tool.md)
- R05 原位补强原页：[r01-006-metrics-dashboard.md](r01-006-metrics-dashboard.md)
- 同模块关联：[r05-003-eval-pcap-accuracy.md](r05-003-eval-pcap-accuracy.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 来源与口径核对（D19-new-001）

以下来源用于「评测集设计：以太网 PHY R05 实战」R05 口径核对（记录 D19-new-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）
