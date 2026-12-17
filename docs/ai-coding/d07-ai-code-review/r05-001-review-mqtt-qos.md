---
title: "MQTT QoS/遗嘱/重连代码审查：以太网 PHY R05 实战"
description: "审查 MQTT 客户端 QoS 幂等、遗嘱、keepalive 与重连退避实现；结合 以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r05", "AI 辅助代码审查", "新写", "eth-phy", "topic/ethernet"]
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

# MQTT QoS/遗嘱/重连代码审查：以太网 PHY R05 实战

「MQTT QoS/遗嘱/重连代码审查：以太网 PHY R05 实战」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-new-001）。 本页按 MQTT QoS/遗嘱/重连代码审查 组织：验收命令为 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…`，通过标准为「断线重连退避可测且不刷屏」，核验日期 2026-12-16；算例口径 种子 7160 示例：帧长 88 B、CRC16=0x8E78、RSSI -50 dBm、退避 1 s、输入约 480 token/输出约 560 token（示例单价折算 USD 0.000816）。

## 输入与约束锚点：MQTT QoS/遗嘱/重连代码审查…（D07-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D07-new-001 |
| 主题焦点 | 审查 MQTT 客户端 QoS 幂等、遗嘱、keepalive 与重连退避实现；结合 以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500… · 记录 D07-new-001 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D07-new-001 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D07-new-001 |
| 主验证命令 | `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…` · 记录 D07-new-001 |
| 验收指标 | 断线重连退避可测且不刷屏 · 记录 D07-new-001 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D07-new-001 |

## 参数、时序与日志速查：MQTT QoS/遗嘱/重连代码审查：以太网…（D07-new-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象 以太网 PHY（D07-new-001） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7160 示例：帧长 88 B、CRC16=0x8E78、RSSI -50 dBm、退避 1 s、输入约 480 token/输出约 560 token（示例单价折算 USD 0.000816） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-new-001 的版本、链接与复查周期 |

## 可核验事实清单（D07-new-001）

- **事实 1：** 审查 CONNECT 报文是否设置 clean_session、keepalive 与 will 主题/消息，避免异常断线不触发遗嘱。（D07-new-001）
- **事实 2：** PUBLISH QoS1 必须处理 PUBACK 丢失后的 DUP 重传，业务层用 msg_id 或业务键幂等。（D07-new-001）
- **事实 3：** 重连需指数退避（1/2/4/8/16/30 s）并在成功后重置计数，避免断网时 tight loop。（D07-new-001）
- **事实 4：** 检查在 MQTT 事件回调中调用阻塞 API 或直接 publish，推荐 enqueue 到队列或 esp_mqtt_client_enqueue。（D07-new-001）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D07-new-001）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D07-new-001）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D07-new-001）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D07-new-001）
- **事实 9：** 审查 MQTT 客户端 QoS 幂等、遗嘱、keepalive 与重连退避实现：本页采用 以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D07-new-001）
- **事实 10：** 种子 7160 示例：帧长 88 B、CRC16=0x8E78、RSSI -50 dBm、退避 1 s、输入约 480 token/输出约 560 token（示例单价折算 USD 0.000816）（D07-new-001）

## 工程场景与边界条件：MQTT QoS/遗嘱/重连代码审查…（D07-new-001）

本页 D07-new-001 处理「MQTT QoS/遗嘱/重连代码审查：以太网 PHY R05 实战」，对象锁定为 以太网 PHY/RJ45 链路与 RMII，方法以 MQTT QoS/遗嘱/重连代码审查 为主线，先固定 种子 7160 示例：帧长 88 B、CRC16=0x8E78、RSSI -50 dBm、退避 1 s、输入约 480 token/输出约 560 token（示例单价折算 USD 0.000816）。（记录 S7160-6618/1） 团队复用时把本页的检查清单和模板放入 以太网 PHY/RJ45 链路与 RMII 的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S7160-6618/2）

对 D07-new-001 的验收而言，QoS1 未幂等导致重复执行控制命令；核对通过后登记 S7160-6618。 现场记录要点：TLS 校验被关闭以图省事；填写时附上 D07-new-001 与编号 S7160-6618。 复核清单第 D07-new-001 项：断线重连退避可测且不刷屏（编号 S7160-6618）。

把上述事实落到 以太网 PHY/RJ45 链路与 RMII 场景：QoS1 重复投递业务只处理一次，最终以 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…` 输出复核（D07-new-001 / S7160-6618）。 执行 MQTT QoS/遗嘱/重连代码审查 时注意：读取 MQTT 事件回调与 publish/subscribe 路径，列出状态机与锁；最终由 D07-new-001 的清单核验（S7160-6618）。 本页 S7160-6618 复算样例：0x8E78（CRC16）、88 B 载荷、-50 dBm、1 s、480/560 token、USD 0.000816，记录于 D07-new-001。

团队复用时把本页的检查清单和模板放入 以太网 PHY/RJ45 链路与 RMII 的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「MQTT QoS/遗嘱/重连代码审查：以太网 PHY R05 实战」）。（记录 S7160-6618/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S7160-6618/4）

现场核对项（D07-new-001）：检查 TLS 配置、证书校验与 SNI 是否开启，同时保留 S7160-6618 的原始输出。 面向 以太网 PHY/RJ45 链路与 RMII，PUBLISH QoS1 必须处理 PUBACK 丢失后的 DUP 重传，业务层用 msg_id 或业务键幂等。（D07-new-001）；若偏差超阈值，按 D07-new-001 的步骤回退（S7160-6618）。 本页证据要求写明：检查在 MQTT 事件回调中调用阻塞 API 或直接 publish，推荐 enqueue 到队列或 esp_mqtt_client_enqueue。（D07-new-001），并据此记录 S7160-6618。 记录 D07-new-001/S7160-6618 的示例参数：88 B 帧、0x8E78 校验、-50 dBm、1 s 退避、480/560 token（USD 0.000816）。

页面 D07-new-001 面向需要交付结果的读者：核心是 以太网 PHY/RJ45 链路与 RMII 的 MQTT QoS/遗嘱/重连代码审查，参数按 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 核对，种子 7160 示例：帧长 88 B、CRC16=0x8E78、RSSI -50 dBm、退避 1 s、输入约 480 token/输出约 560 token（示例单价折算 USD 0.000816）。（记录 S7160-6618/5） 示例值核对行（D07-new-001 / S7160-6618）：88 B、CRC16=0x8E78、-50 dBm、退避 1 s、token 480/560、费用 USD 0.000816。 遗留项须写清影响范围、临时绕过方式与到期复查日；D07-new-001 记录不得只留结论。（记录 S7160-6618/6）

检查 D07-new-001 时不要漏掉：100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D07-new-001）；把它对应到编号 S7160-6618 的命令输出。 结合 以太网 PHY/RJ45 链路与 RMII 的现场条件，以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节（补充：见「MQTT QoS/遗嘱/重连代码审查：以太网 PHY R05 实战」）。（D07-new-001）；在 D07-new-001 中以 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…` 复验并登记 S7160-6618。 工作底稿里应保留这一条：种子 7160 示例：帧长 88 B、CRC16=0x8E78、RSSI -50 dBm、退避 1 s、输入约 480 token/输出约 560 token（示例单价折算 USD 0.000816）（D07-new-001）（D07-new-001 / S7160-6618）。

## 实践要点速览（8 条）（D07-new-001）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…` 的退出码/摘要，再决定是否修改配置或代码。 记录 D07-new-001：对象 以太网 PHY/RJ45 链路与 RMII，方法 MQTT QoS/遗嘱/重连代码审查，验收命令 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…`。
2. **输入证据与上下文。** 把 ESP-IDF Ethernet 文档 的适用版本、章节与本地 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 review-mqtt-qos，来源锚点 ESP-IDF Ethernet 文档，算例/预算 种子 7160 示例：帧长 88 B、CRC16=0x8E78、RSSI -50 dBm、退避 1 s、输入约 480 token/输出约 560 token（示例单价折算 USD 0.000816）。
3. **事实参数与口径。** 参数与寄存器以 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 为准，写清单位、位宽与条件（如 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…）；涉及写 1 清除/只读位需回读确认。 核验口径 D07-new-001：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D07-new-001：先执行 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D07-new-001）：断线重连退避可测且不刷屏；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D07-new-001）：QoS1 未幂等导致重复执行控制命令；次级风险 keepalive 期间无 PINGREQ 被 broker 断开。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按 种子 7160 示例：帧长 88 B、CRC16=0x8E78、RSSI -50 dBm、退避 1 s、输入约 480 token/输出约 560 token（示例单价折算 USD 0.000816） 记录。 边界记录（D07-new-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D07-new-001）：下次重跑 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D07-new-001）

以下命令按 以太网 PHY/RJ45 链路与 RMII 与 MQTT QoS/遗嘱/重连代码审查 的路径改写后执行，输出与版本需保存到证据目录（记录 D07-new-001）（补充：见「MQTT QoS/遗嘱/重连代码审查：以太网 PHY R05 实战」）。

```bash
tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.topic -e mqtt.qos -e mqtt.dup
mosquitto_sub -h broker -p 8883 --cafile ca.crt -t '#' -v -q 1 -d
git diff --check
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 7160 示例：帧长 88 B、CRC16=0x8E78、RSSI -50 dBm、退避 1 s、输入约 480 token/输出约 560 token（示例单价折算 USD 0.000816）
sha256sum evidence_D07-new-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-new-001）

```json
{
  "topic": "review-mqtt-qos",
  "domain": "eth-phy",
  "steps": [
    "读取 MQTT 事件回调与 publish/subscribe 路径，列出状态机与锁。",
    "模拟 broker 断线、PUBACK 丢失与重复投递，检查幂等与退避。"
  ],
  "checks": [
    "断线重连退避可测且不刷屏",
    "QoS1 重复投递业务只处理一次",
    "TLS 校验默认开启且证书过期有明确日志"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D07-new-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「MQTT QoS/遗嘱/重连代码审查：以太网 PHY…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「MQTT QoS/遗嘱/重连代码审查：以太网 PHY…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「MQTT QoS/遗嘱/重连代码审查：以太网 PHY…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「MQTT QoS/遗嘱/重连代码审查：以太网 PHY…」核对：断线重连退避可测且不刷屏 | 是否满足「断线重连退避可测且不刷屏」 | 命令 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3'… | 通过 / 需复核（D07-new-001） |
| 检查维度 5 | 「MQTT QoS/遗嘱/重连代码审查：以太网 PHY…」核对：QoS1 重复投递业务只处理一次 | 是否满足「QoS1 重复投递业务只处理一次」 | 命令 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3'… | 通过 / 需复核（D07-new-001） |

## 预算、重试与时间口径（D07-new-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 480 token / 输出约 560 token | 按示例单价折算 USD 0.000816；种子 7160 示例：帧长 88 B、CRC16=0x8E78、RSSI -50 dBm、退避 1 s、输入约 480 token/输出约 560 token（示例单价折算 USD 0.000816） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -50 dBm，帧长 88 B，CRC16=0x8E78 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-new-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D07-new-001）

- **误区 1：** 把「QoS1 未幂等导致重复执行控制命令」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-new-001）。 纠正：keepalive 期间无 PINGREQ 被 broker 断开（记录 D07-new-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档 的适用版本/章节需与 以太网 PHY/RJ45 链路与 RMII 匹配（D07-new-001）。 纠正：TLS 校验被关闭以图省事（记录 D07-new-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 keepalive 期间无 PINGREQ 被 broker 断开，必须保留失败输出与 diff（D07-new-001）。 纠正：事件回调内阻塞导致看门狗复位（记录 D07-new-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7160 示例：帧长 88 B、CRC16=0x8E78、RSSI -50 dBm、退避 1 s、输入约 480 token/输出约 560 token（示例单价折算 USD 0.000816） 仅作口径说明，上板需仪器与环境记录（D07-new-001）。 纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D07-new-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-new-001）。 纠正：PHY 地址 strap 冲突（记录 D07-new-001）。

## 验收核对表（D07-new-001）

- [ ] 断线重连退避可测且不刷屏（D07-new-001）
- [ ] QoS1 重复投递业务只处理一次（D07-new-001）
- [ ] TLS 校验默认开启且证书过期有明确日志（D07-new-001）
- [ ] 遗嘱消息异常断线可触发（D07-new-001）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D07-new-001）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D07-new-001）
- [ ] 已保存 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…` 的原始输出、退出码与版本/日期（2026-12-16…（D07-new-001）
- [ ] 已核对 ESP-IDF Ethernet 文档 的适用版本/章节并标注来源（D07-new-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-new-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-new-001）

## 延伸阅读（D07-new-001）

- R05 配套深化页：[r05-deepen-001-review-mqtt-qos-cross-tool.md](r05-deepen-001-review-mqtt-qos-cross-tool.md)
- R05 原位补强原页：[r01-004-security-review-permissions.md](r01-004-security-review-permissions.md)
- 同模块关联：[r05-012-review-test-coverage.md](r05-012-review-test-coverage.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 引用来源与核验（D07-new-001）

以下来源用于「MQTT QoS/遗嘱/重连代码审查：以太网 PHY R05…」R05 口径核对（记录 D07-new-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-001）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-001）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-001）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-001）
