---
title: "深化：专题：错误码知识库（以太网 PHY）——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕「 专题：错误码知识库（以太网 PHY）」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d10-knowledge-rag/r05-004-rag-error-code-kb.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 专题：错误码知识库（以太网 PHY）——抓包/串口命令审批与沙箱

「深化：专题：错误码知识库（以太网 PHY）——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-deepen-004）。本页按抓包/串口命令审批与沙箱组织：验收命令为 `grep -rn 'WIFI_REASON_NO_AP_FOUND' $IDF_PATH/components/esp_wi…`，通过标准为「每条含来源/版本」，核验日期 2026-12-16；算例口径种子 518 示例：帧长 46 B、CRC16=0x3C26、RSSI -63 dBm、退避 8 s、输入约 838 token/输出约 158 token（示例单价折算 USD 0.000441）。

## 场景锚点与输入事实：深化：专题：错误码知识库（以太网…（D10-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D10-deepen-004 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕「 专题：错误码知识库（以太网 PHY）」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D10-deepen-004 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D10-deepen-004 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D10-deepen-004 |
| 主验证命令 | `grep -rn 'WIFI_REASON_NO_AP_FOUND' $IDF_PATH/components/esp_wi…` · 记录 D10-deepen-004 |
| 验收指标 | 每条含来源/版本 · 记录 D10-deepen-004 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D10-deepen-004 |

## 协议字段与现象速查：深化：专题：错误码知识库（以太网…（D10-deepen-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D10-deepen-004） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 518 示例：帧长 46 B、CRC16=0x3C26、RSSI -63 dBm、退避 8 s、输入约 838 token/输出约 158 token（示例单价折算 USD 0.000441） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-deepen-004 的版本、链接与复查周期 |

## 事实与参数记录（D10-deepen-004）

- **事实 1：** 每条错误码记录：栈/芯片、码值（dec/hex）、符号名、含义、常见原因、验证命令、来源版本。（D10-deepen-004）
- **事实 2：** 同码值不同栈分开存储（如 202 在 Wi-Fi、MQTT、HTTP 含义不同）。（D10-deepen-004）
- **事实 3：** 检索时要求提供栈/芯片上下文，缺上下文先澄清。（D10-deepen-004）
- **事实 4：** 定期用头文件/规范校验码表，过期条目归档。（D10-deepen-004）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D10-deepen-004）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D10-deepen-004）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D10-deepen-004）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D10-deepen-004）
- **事实 9：** 构建 Wi-Fi/BLE/MQTT/CoAP/LwIP/TLS 错误码知识库，含含义、原因、证据与修复：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D10-deepen-004）
- **事实 10：** 种子 518 示例：帧长 46 B、CRC16=0x3C26、RSSI -63 dBm、退避 8 s、输入约 838 token/输出约 158 token（示例单价折算 USD 0.000441）（D10-deepen-004）

## 场景说明与限制条件：深化：专题：错误码知识库（以太网…（D10-deepen-004）

对「深化：专题：错误码知识库（以太网 PHY）——抓包/串口命令审批与沙箱」而言（D10-deepen-004），最省时间的顺序是先核对 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按抓包/串口命令审批与沙箱执行并保留 `grep -rn 'WIFI_REASON_NO_AP_FOUND' $IDF_PATH/components/esp_wi…` 的原始输出（补充：见「深化：专题：错误码知识库（以太网 PHY）——抓包/串口命令审批与沙箱」）。（记录 S0518-4193/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S0518-4193/2）

检查 D10-deepen-004 时不要漏掉：RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms；把它对应到编号 S0518-4193 的命令输出。复核 D10-deepen-004 时逐字确认：典型故障现象：link down（carrier=0）（S0518-4193）。本页证据要求写明：典型故障现象：高速丢包/CRC 错误增长，并据此记录 S0518-4193。

在执行记录中补充：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full，并由 D10-deepen-004 的验收清单核对（S0518-4193）。面向以太网 PHY/RJ45 链路与 RMII，日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d；若偏差超阈值，按 D10-deepen-004 的步骤回退（S0518-4193）。对 D10-deepen-004 的预算口径（S0518-4193）：输入 838 token、输出 158 token、折算 USD 0.000441；伴随 0x3C26/46 B/-63 dBm/8 s 的复算参数。

如果 ESP-IDF Ethernet 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「深化：专题：错误码知识库（以太网 PHY）——抓包/串口命令审批与沙箱」）。（记录 S0518-4193/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类以太网 PHY/RJ45 链路与 RMII 故障先读本页清单避免重复踩坑。（记录 S0518-4193/4）

对 D10-deepen-004 的验收而言，补充原因与验证命令，人工审核；核对通过后登记 S0518-4193。面向以太网 PHY/RJ45 链路与 RMII，同码值不同栈分开存储（如 202 在 Wi-Fi、MQTT、HTTP 含义不同）。（D10-deepen-004）；若偏差超阈值，按 D10-deepen-004 的步骤回退（S0518-4193）。本页证据要求写明：定期用头文件/规范校验码表，过期条目归档。（D10-deepen-004），并据此记录 S0518-4193。编号 S0518-4193（D10-deepen-004）的算例条件：CRC16=0x3C26，帧长 46 B，信号 -63 dBm，重试退避 8 s，预算 838+158 token（USD 0.000441）。

对「深化：专题：错误码知识库（以太网 PHY）——抓包/串口命令审批与沙箱」而言（D10-deepen-004），最省时间的顺序是先核对 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按抓包/串口命令审批与沙箱执行并保留 `grep -rn 'WIFI_REASON_NO_AP_FOUND' $IDF_PATH/components/esp_wi…` 的原始输出（补充：见「深化：专题：错误码知识库（以太网 PHY）——抓包/串口命令审批与沙箱」）。（记录 S0518-4193/5） 对 D10-deepen-004 的预算口径（S0518-4193）：输入 838 token、输出 158 token、折算 USD 0.000441；伴随 0x3C26/46 B/-63 dBm/8 s 的复算参数。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「深化：专题：错误码知识库（以太网 PHY）——抓包/串口命令审批与沙箱」）。（记录 S0518-4193/6）

现场核对项（D10-deepen-004）：100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯（补充：见「深化：专题：错误码知识库（以太网 PHY）——抓包/串口命令审批与沙箱」）。（D10-deepen-004），同时保留 S0518-4193 的原始输出。从以太网 PHY/RJ45 链路与 RMII 的观测点出发，以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节（补充：见「深化：专题：错误码知识库（以太网 PHY）——抓包/串口命令审批与沙箱」）。（D10-deepen-004）；D10-deepen-004 的复跑结果记入 S0518-4193。现场核对项（D10-deepen-004）：种子 518 示例：帧长 46 B、CRC16=0x3C26、RSSI -63 dBm、退避 8 s、输入约 838 token/输出约 158 token（示例单价折算 USD 0.000441）（D10-deepen-004），同时保留 S0518-4193 的原始输出。

## 交付要点（8 条）（D10-deepen-004）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `grep -rn 'WIFI_REASON_NO_AP_FOUND' $IDF_PATH/components/esp_wi…` 的退出码/摘要，再决定是否修改配置或代码。记录 D10-deepen-004：对象以太网 PHY/RJ45 链路与 RMII，方法抓包/串口命令审批与沙箱，验收命令 `grep -rn 'WIFI_REASON_NO_AP_FOUND' $IDF_PATH/components/esp_wi…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 rag-error-code-kb-capture-perm，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 518 示例：帧长 46 B、CRC16=0x3C26、RSSI -63 dBm、退避 8 s、输入约 838 token/输出约 158 token（示例单价折算 USD 0.000441）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Ethernet 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D10-deepen-004：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D10-deepen-004：先执行 `grep -rn 'WIFI_REASON_NO_AP_FOUND' $IDF_PATH/components/esp_wi…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D10-deepen-004）：每条含来源/版本；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：不同栈码值混淆；次级风险：只给含义不给处理。两者都应写成反例/失败注入并加入回归集。反例记录（D10-deepen-004）：不同栈码值混淆；次级风险只给含义不给处理。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D10-deepen-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D10-deepen-004）：下次重跑 `grep -rn 'WIFI_REASON_NO_AP_FOUND' $IDF_PATH/components/esp_wi…`，更新来源日期与遗留项清单。

## 可执行示例与模板（D10-deepen-004）

以下命令按以太网 PHY/RJ45 链路与 RMII 与抓包/串口命令审批与沙箱的路径改写后执行，输出与版本需保存到证据目录（记录 D10-deepen-004）。

```bash
grep -rn 'WIFI_REASON_NO_AP_FOUND' $IDF_PATH/components/esp_wifi/include/
grep -rn 'ESP_ERR_OTA' $IDF_PATH/components/esp_system/include/
python3 tools/err_kb.py lookup --stack wifi --code 202
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 518 示例：帧长 46 B、CRC16=0x3C26、RSSI -63 dBm、退避 8 s、输入约 838 token/输出约 158 token（示例单价折算 USD 0.000441）
sha256sum evidence_D10-deepen-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-deepen-004）

```json
{
  "topic": "rag-error-code-kb",
  "domain": "eth-phy",
  "steps": [
    "从头文件/规范抽取错误码与符号名。",
    "补充原因与验证命令，人工审核。"
  ],
  "checks": [
    "每条含来源/版本",
    "按栈过滤正确",
    "抽样核对一致"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D10-deepen-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：专题：错误码知识库（以太网 PHY…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：专题：错误码知识库（以太网 PHY…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：专题：错误码知识库（以太网 PHY…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：专题：错误码知识库（以太网 PHY…」核对：每条含来源/版本 | 是否满足「每条含来源/版本」 | 命令 `grep -rn 'WIFI_REASON_NO_AP_FOUND' \$IDF_PATH… | 通过 / 需复核（D10-deepen-004） |
| 检查维度 5 | 「深化：专题：错误码知识库（以太网 PHY…」核对：按栈过滤正确 | 是否满足「按栈过滤正确」 | 命令 `grep -rn 'WIFI_REASON_NO_AP_FOUND' \$IDF_PATH… | 通过 / 需复核（D10-deepen-004） |

## 预算、重试与时间口径（D10-deepen-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 838 token / 输出约 158 token | 按示例单价折算 USD 0.000441；种子 518 示例：帧长 46 B、CRC16=0x3C26、RSSI -63 dBm、退避 8 s、输入约 838 token/输出约 158 token（示例单价折算 USD 0.000441） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -63 dBm，帧长 46 B，CRC16=0x3C26 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-deepen-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D10-deepen-004）

- **误区 1：** 把「不同栈码值混淆」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-deepen-004）。纠正：只给含义不给处理（记录 D10-deepen-004）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D10-deepen-004）。纠正：版本过时符号被删（记录 D10-deepen-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖只给含义不给处理，必须保留失败输出与 diff（D10-deepen-004）。纠正：无来源无法核验（记录 D10-deepen-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 518 示例：帧长 46 B、CRC16=0x3C26、RSSI -63 dBm、退避 8 s、输入约 838 token/输出约 158 token（示例单价折算 USD 0.000441） 仅作口径说明，上板需仪器与环境记录（D10-deepen-004）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D10-deepen-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-deepen-004）。纠正：PHY 地址 strap 冲突（记录 D10-deepen-004）。

## 交付前自查（D10-deepen-004）

- [ ] 每条含来源/版本（D10-deepen-004）
- [ ] 按栈过滤正确（D10-deepen-004）
- [ ] 抽样核对一致（D10-deepen-004）
- [ ] 未知码返回未收录（D10-deepen-004）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D10-deepen-004）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D10-deepen-004）
- [ ] 已保存 `grep -rn 'WIFI_REASON_NO_AP_FOUND' $IDF_PATH/components/esp_wi…` 的原始输出、退出码与版本/日期（2026-12-16…（D10-deepen-004）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D10-deepen-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-deepen-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-deepen-004）

## 延伸阅读（D10-deepen-004）

- 基础页：[r05-004-rag-error-code-kb.md](r05-004-rag-error-code-kb.md)
- 同模块关联：[r05-deepen-006-rag-citation-grounding-routing-context.md](r05-deepen-006-rag-citation-grounding-routing-context.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

## 引用来源与核验（D10-deepen-004）

以下来源用于「深化：专题：错误码知识库（以太网 PHY）——抓包…」 口径核对（记录 D10-deepen-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-004）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-004）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-004）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-004）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-004）

---

**上一篇**：[抓包与日志检索——面向LoRaWAN的操作与验收——网络出口、代理与离线回退](./r05-deepen-003-rag-pcap-log-retrieval-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RTOS 网络崩溃项目版本差异知识库指南——MCP 工具权限与数据外发](./r05-deepen-005-rag-version-diff-mcp-perm.md)
