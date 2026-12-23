---
title: "深化：固件/原理图外发控制——面向以太网 PHY的操作与验收——模型路由、上下文窗口与长日志"
description: "模型路由、上下文窗口与长日志：围绕「固件/原理图外发控制——面向以太网 PHY的操作与验收」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d13-security-compliance/r05-003-firmware-egress-control.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 固件/原理图外发控制——面向以太网 PHY的操作与验收——模型路由、上下文窗口与长日志

「深化：固件/原理图外发控制——面向以太网 PHY的操作与验收——模型路由、上下文窗口与长日志」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D13-deepen-003）。本页按模型路由、上下文窗口与长日志组织：验收命令为 `iptables -L -n -v | grep -E '443|8883'`，通过标准为「受限资产清单明确」，核验日期 2026-12-16；算例口径种子 3448 示例：帧长 96 B、CRC16=0x07F8、RSSI -78 dBm、退避 8 s、输入约 968 token/输出约 208 token（示例单价折算 USD 0.00054）。

## 事实速查与参数表：深化：固件/原理图外发控制——面向以太网…（D13-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D13-deepen-003 |
| 主题焦点 | 模型路由、上下文窗口与长日志：围绕「固件/原理图外发控制——面向以太网 PHY的操作与验收」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D13-deepen-003 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D13-deepen-003 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D13-deepen-003 |
| 主验证命令 | `iptables -L -n -v \| grep -E '443\|8883'` · 记录 D13-deepen-003 |
| 验收指标 | 受限资产清单明确 · 记录 D13-deepen-003 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D13-deepen-003 |

## 现场速查卡：深化：固件/原理图外发控制——面向以太网…（D13-deepen-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D13-deepen-003） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3448 示例：帧长 96 B、CRC16=0x07F8、RSSI -78 dBm、退避 8 s、输入约 968 token/输出约 208 token（示例单价折算 USD 0.00054） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D13-deepen-003 的版本、链接与复查周期 |

## 具体事实（10 项）（D13-deepen-003）

- **事实 1：** 数据分级为受限的固件二进制、完整源码、原理图与客户数据默认禁止出内网。（D13-deepen-003）
- **事实 2：** 需要云端分析时先脱敏/抽取最小片段（函数片段、寄存器列表、日志摘要）并审批。（D13-deepen-003）
- **事实 3：** 网络层用出口白名单/代理阻断未批准域名，终端/浏览器插件同步管控。（D13-deepen-003）
- **事实 4：** D04/D09 工具沙箱禁止挂载完整固件与签名密钥目录。（D13-deepen-003）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D13-deepen-003）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D13-deepen-003）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D13-deepen-003）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D13-deepen-003）
- **事实 9：** 禁止机密固件镜像、原理图、客户数据发送到未批准的云端模型/工具：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D13-deepen-003）
- **事实 10：** 种子 3448 示例：帧长 96 B、CRC16=0x07F8、RSSI -78 dBm、退避 8 s、输入约 968 token/输出约 208 token（示例单价折算 USD 0.00054）（D13-deepen-003）

## 工程场景与边界条件：深化：固件/原理图外发控制——面向以太网…（D13-deepen-003）

把「深化：固件/原理图外发控制——面向以太网 PHY的操作与验收——模型路由、上下文窗口与长日志」当作一次可复跑的小工程（D13-deepen-003）：对象以太网 PHY/RJ45 链路与 RMII，关键约束 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，并用模型路由、上下文窗口与长日志固定变量。（记录 S3448-8089/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF Ethernet 文档的版本与访问日期。（记录 S3448-8089/2）

在 D13-deepen-003 的核查（编号 S3448-8089）中，典型故障现象：高速丢包/CRC 错误增长。现场记录要点：日志样例：E (3400) eth: phy read timeout addr=0；填写时附上 D13-deepen-003 与编号 S3448-8089。对 D13-deepen-003 的验收而言，开发者私自发固件到个人云盘/API；核对通过后登记 S3448-8089。

结合模型路由、上下文窗口与长日志，配置出口白名单与工具沙箱挂载；若与预期不符，按 S3448-8089 回到原始证据定位（D13-deepen-003）。另一条可核验信息：需要云端分析时先脱敏/抽取最小片段（函数片段、寄存器列表、日志摘要）并审批。（D13-deepen-003）；它决定以太网 PHY/RJ45 链路与 RMII 的排错顺序与回退点（D13-deepen-003 / S3448-8089）（补充：见「深化：固件/原理图外发控制——面向以太网 PHY的操作与验收——模型路由、上下文窗口与长日志」）。记录 D13-deepen-003/S3448-8089 的示例参数：96 B 帧、0x07F8 校验、-78 dBm、8 s 退避、968/208 token（USD 0.00054）。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「深化：固件/原理图外发控制——面向以太网 PHY的操作与验收——模型路由、上下文窗口与长日志」）。（记录 S3448-8089/3） 验收以「受限资产清单明确」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S3448-8089/4）

现场核对项（D13-deepen-003）：D04/D09 工具沙箱禁止挂载完整固件与签名密钥目录。（D13-deepen-003），同时保留 S3448-8089 的原始输出。在执行记录中补充：100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯（补充：见「深化：固件/原理图外发控制——面向以太网 PHY的操作与验收——模型路由、上下文窗口与长日志」）。（D13-deepen-003），并由 D13-deepen-003 的验收清单核对（S3448-8089）。现场记录要点：以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节（补充：见「深化：固件/原理图外发控制——面向以太网 PHY的操作与验收——模型路由、上下文窗口与长日志」）。（D13-deepen-003）；填写时附上 D13-deepen-003 与编号 S3448-8089。本页 D13-deepen-003 的种子算例（S3448-8089）：帧长 96 B、CRC16=0x07F8、RSSI -78 dBm、退避 8 s、输入约 968 token/输出约 208 token（USD 0.00054）。

本页 D13-deepen-003 处理「深化：固件/原理图外发控制——面向以太网 PHY的操作与验收——模型路由、上下文窗口与长日志」，对象锁定为以太网 PHY/RJ45 链路与 RMII，方法以模型路由、上下文窗口与长日志为主线，先固定种子 3448 示例：帧长 96 B、CRC16=0x07F8、RSSI -78 dBm、退避 8 s、输入约 968 token/输出约 208 token（示例单价折算 USD 0.00054）。（记录 S3448-8089/5） 记录 D13-deepen-003/S3448-8089 的示例参数：96 B 帧、0x07F8 校验、-78 dBm、8 s 退避、968/208 token（USD 0.00054）。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类以太网 PHY/RJ45 链路与 RMII 故障先读本页清单避免重复踩坑（补充：见「深化：固件/原理图外发控制——面向以太网 PHY的操作与验收——模型路由、上下文窗口与长日志」）。（记录 S3448-8089/6）

记录 D13-deepen-003 的关键前提：种子 3448 示例：帧长 96 B、CRC16=0x07F8、RSSI -78 dBm、退避 8 s、输入约 968 token/输出约 208 token（示例单价折算 USD 0.00054）（D13-deepen-003）；对应 S3448-8089 的证据文件。在执行记录中补充：BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05，并由 D13-deepen-003 的验收清单核对（S3448-8089）。将 STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 列为 D13-deepen-003 的必填证据（编号 S3448-8089）。

## 实践要点速览（8 条）（D13-deepen-003）

1. **范围与完成定义。** 处理「深化：固件/原理图外发控制——面向以太网 PHY的操作与验收——模型路由、上下文窗口与长日志」时先固定完成定义：以 `iptables -L -n -v | grep -E '443|8883'` 复跑并满足「受限资产清单明确」，改动范围限定在以太网 PHY/RJ45 链路与 RMII，不顺手修改无关模块。记录 D13-deepen-003：对象以太网 PHY/RJ45 链路与 RMII，方法模型路由、上下文窗口与长日志，验收命令 `iptables -L -n -v | grep -E '443|8883'`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 firmware-egress-control-routing-context，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 3448 示例：帧长 96 B、CRC16=0x07F8、RSSI -78 dBm、退避 8 s、输入约 968 token/输出约 208 token（示例单价折算 USD 0.00054）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Ethernet 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D13-deepen-003：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D13-deepen-003：先执行 `iptables -L -n -v | grep -E '443|8883'` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D13-deepen-003）：受限资产清单明确；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D13-deepen-003）：开发者私自发固件到个人云盘/API；次级风险脱敏不彻底包含客户标识。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3448 示例：帧长 96 B、CRC16=0x07F8、RSSI -78 dBm、退避 8 s、输入约 968 token/输出约 208 token（示例单价折算 USD 0.00054） 记录。边界记录（D13-deepen-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `iptables -L -n -v | grep -E '443|8883'` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D13-deepen-003）：下次重跑 `iptables -L -n -v | grep -E '443|8883'`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D13-deepen-003）

以下命令按以太网 PHY/RJ45 链路与 RMII 与模型路由、上下文窗口与长日志的路径改写后执行，输出与版本需保存到证据目录（记录 D13-deepen-003）（补充：见「深化：固件/原理图外发控制——面向以太网 PHY的操作与验收——模型路由、上下文窗口与长日志」）。

```bash
iptables -L -n -v | grep -E '443|8883'
find . -name '*.bin' -o -name '*.pdf' | head
python3 tools/egress_test.py --expect-blocked firmware.bin
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 3448 示例：帧长 96 B、CRC16=0x07F8、RSSI -78 dBm、退避 8 s、输入约 968 token/输出约 208 token（示例单价折算 USD 0.00054）
sha256sum evidence_D13-deepen-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D13-deepen-003）

```json
{
  "topic": "firmware-egress-control",
  "domain": "eth-phy",
  "steps": [
    "标记受限资产与存放位置。",
    "配置出口白名单与工具沙箱挂载。"
  ],
  "checks": [
    "受限资产清单明确",
    "外发阻断测试通过",
    "例外有审批与到期"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D13-deepen-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：固件/原理图外发控制——面向以太网…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：固件/原理图外发控制——面向以太网…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：固件/原理图外发控制——面向以太网…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：固件/原理图外发控制——面向以太网…」核对：受限资产清单明确 | 是否满足「受限资产清单明确」 | 命令 `iptables -L -n -v \| grep -E '443\|8883'` 输出… | 通过 / 需复核（D13-deepen-003） |
| 检查维度 5 | 「深化：固件/原理图外发控制——面向以太网…」核对：外发阻断测试通过 | 是否满足「外发阻断测试通过」 | 命令 `iptables -L -n -v \| grep -E '443\|8883'` 输出… | 通过 / 需复核（D13-deepen-003） |

## token/重试预算表（D13-deepen-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 968 token / 输出约 208 token | 按示例单价折算 USD 0.00054；种子 3448 示例：帧长 96 B、CRC16=0x07F8、RSSI -78 dBm、退避 8 s、输入约 968 token/输出约 208 token（示例单价折算 USD 0.00054） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -78 dBm，帧长 96 B，CRC16=0x07F8 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D13-deepen-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D13-deepen-003）

- **误区 1：** 把「开发者私自发固件到个人云盘/API」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D13-deepen-003）。纠正：脱敏不彻底包含客户标识（记录 D13-deepen-003）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D13-deepen-003）。纠正：审批例外永久有效（记录 D13-deepen-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖脱敏不彻底包含客户标识，必须保留失败输出与 diff（D13-deepen-003）。纠正：无外发审计（记录 D13-deepen-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3448 示例：帧长 96 B、CRC16=0x07F8、RSSI -78 dBm、退避 8 s、输入约 968 token/输出约 208 token（示例单价折算 USD 0.00054） 仅作口径说明，上板需仪器与环境记录（D13-deepen-003）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D13-deepen-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D13-deepen-003）。纠正：PHY 地址 strap 冲突（记录 D13-deepen-003）。

## 验收核对表（D13-deepen-003）

- [ ] 受限资产清单明确（D13-deepen-003）
- [ ] 外发阻断测试通过（D13-deepen-003）
- [ ] 例外有审批与到期（D13-deepen-003）
- [ ] 审计可追溯（D13-deepen-003）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D13-deepen-003）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D13-deepen-003）
- [ ] 已保存 `iptables -L -n -v | grep -E '443|8883'` 的原始输出、退出码与版本/日期（2026-12-16）（D13-deepen-003）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D13-deepen-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D13-deepen-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D13-deepen-003）

## 相关页面（D13-deepen-003）

- 基础页：[r05-003-firmware-egress-control.md](r05-003-firmware-egress-control.md)
- 同模块关联：[r05-deepen-004-license-audit-network-team-seat.md](r05-deepen-004-license-audit-network-team-seat.md)
- 跨模块阅读 D16：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)

## 来源与口径核对（D13-deepen-003）

以下来源用于「深化：固件/原理图外发控制——面向以太网…」 口径核对（记录 D13-deepen-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-003）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-003）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-003）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-003）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-003）

---

**上一篇**：[LoRa/LoRaWAN 入网与距离排错场景下的抓包脱敏与保存——MCP 工具权限与数据外](./r05-deepen-002-pcap-redaction-mcp-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：网络库/工具许可审计（RTOS 网络崩溃）——团队席位、成本与退出迁移](./r05-deepen-004-license-audit-network-team-seat.md)
