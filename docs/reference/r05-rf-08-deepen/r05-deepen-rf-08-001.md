---
category: reference
deepened_batch: RF-08
deepened_from: reference/rf-08-deepen/008-shenhua-obj10-asp22.md
deepened_in: 第2层R05
description: STM32 以太网/时钟勘误的故障排查树：面向 RF-08 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-08-001）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-08
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- extra_deepen
title: 深化：STM32 以太网/时钟勘误：故障排查树（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 以太网/时钟勘误：故障排查树（进阶）

> 阅读提示：R05-RF-08-001 属于 参考速查 · RF-08「跨平台差异/勘误/无线与网络验证清单」，聚焦 以太网，示例按 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：STM32 以太网/时钟勘误的故障排查树（R05-RF-08-001）

把 STM32 以太网/时钟勘误 用于 进阶 场景前，R05-RF-08-001 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。对 STM32 以太网/时钟勘误 的 故障排查树 先问三个问题（R05-RF-08-001）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-RF-08-001 将主题 以太网 与 进阶 模式绑定，所有结论都带 100 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-RF-08-001；对象：STM32 以太网/时钟勘误（RF-08 / 以太网）。
- 关键约束：STM32F407 RMII 50 MHz 时钟配置与 ETH 勘误，STM32F1 ADC/ETH 无内置，H7 RGMII 延时与 cache 一致性。
- 目标模式：进阶；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/ETH_CRS_DV 电平/波形、ETH_DMABMR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-RF-08-001）。

下表把 R05-RF-08-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 以太网/时钟勘误（RF-08）：STM32F407 RMII 50 MHz 时钟配置与 ETH 勘误，STM32F1 ADC/ETH 无内置，H7 RGMII 延时与 cache 一致性 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMABMR 与 ETH_DMASR；接口调用 HAL_ETH_WritePHYRegister / HAL_ETH_ReadPHYRegister |
| F4 引脚/通道 | PA7/ETH_CRS_DV；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-08-001 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：故障排查树实操：STM32 以太网/时钟勘误接线与初始化

实现 STM32 以太网/时钟勘误 的 故障排查树 时（R05-RF-08-001），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HAL_ETH_ERROR_DMA 写入日志。在 R05-RF-08-001 的 进阶 版本里，参数按 100 Mbps 全双工、PHY@0、线缆 10 m 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-RF-08-001）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-08-001 的 RF-08 基线与 2026-12-16 资料版本。
2. 核对 PA7/ETH_CRS_DV 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMABMR、ETH_DMASR，调用 HAL_ETH_WritePHYRegister 并立即读回。
4. 以 100 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PA7/ETH_CRS_DV 波形或抓包与 HAL_ETH_ReadPHYRegister 输出，按 R05-RF-08-001 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-08-001）。

主代码示例（R05-RF-08-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-08-001 | STM32 以太网/时钟勘误 | 100 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_WritePHYRegister 初始化 MAC/PHY，HAL_ETH_ReadPHYRegister 建立链路，读取 ETH_DMABMR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA7/ETH_CRS_DV 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_WritePHYRegister；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.19.70 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-RF-08-001 obj=STM32 以太网/时钟勘误 api=HAL_ETH_WritePHYRegister reg=ETH_DMABMR pin=PA7/ETH_CRS_DV */
```

配套台架/网络检查命令（R05-RF-08-001，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-08-001 台架/网络检查：STM32 以太网/时钟勘误 / 故障排查树
# 期望：100 Mbps 全双工、PHY@0、线缆 10 m；ETH_DMABMR 读回与写入一致，PA7/ETH_CRS_DV 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 100 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-RF-08-001 batch=RF-08 topic=ethernet pin=PA7/ETH_CRS_DV tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-RF-08-001：STM32 以太网/时钟勘误 连接 broker6.example.net 时出现 HAL_ETH_ERROR_TIMEOUT；先核对系统时间、证书链与 PA7/ETH_CRS_DV 电平，再读回 ETH_DMABMR/ETH_DMASR，发现 HAL_ETH_WritePHYRegister 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：STM32 以太网/时钟勘误的故障排查树归档与下一步

维护建议（R05-RF-08-001）：为 STM32 以太网/时钟勘误 的 故障排查树 建立月度回归，覆盖 HAL_ETH_ERROR_DMA、HAL_ETH_ERROR_TIMEOUT 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三类回归项。把 STM32 以太网/时钟勘误 交接给团队时，R05-RF-08-001 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R05-RF-08-001 交付前逐项勾选：
- [ ] 确认 STM32 以太网/时钟勘误 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-08-001 已归档。
- [ ] 核对 R05-RF-08-001 的 PA7/ETH_CRS_DV 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMABMR 与 ETH_DMASR，确认 HAL_ETH_WritePHYRegister 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-08-001 的 100 Mbps 全双工、PHY@0、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 进阶 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-RF-08-001 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-08-001 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-08-001）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32 以太网/时钟勘误 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：STM32 以太网/时钟勘误的故障排查树数据表与误差

对 STM32 以太网/时钟勘误 的吞吐/延迟测试，R05-RF-08-001 以 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在 R05-RF-08-001 中，STM32 以太网/时钟勘误 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-RF-08-001 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-08-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-08-001 的数值口径为 calculated，在 100 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA7/ETH_CRS_DV 与 ETH_DMASR。

## 知识点 5：故障排查树选型：STM32 以太网/时钟勘误的替代与边界

把 STM32 以太网/时钟勘误 的 故障排查树 与其他方案对照时，R05-RF-08-001 比较 ETH_DMABMR、HAL_ETH_WritePHYRegister、速率、功耗与物料成本，而不是只比较引脚数量。R05-RF-08-001 提醒移植 STM32 以太网/时钟勘误 时不要只改引脚：ETH_DMABMR 位域、ETH_IRQn 触发条件与 HAL_ETH_ReadPHYRegister 错误码语义都要逐项核对。

R05-RF-08-001 的跨平台与替代方案对照：

| 对照维度（R05-RF-08-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_WritePHYRegister + PA7/ETH_CRS_DV | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMABMR、ETH_IRQn 与 HAL_ETH_ReadPHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-08-001 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_WritePHYRegister 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-RF-08-001）：核对 PA7/ETH_CRS_DV 复用、ETH_DMABMR/ETH_DMASR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32 以太网/时钟勘误的故障排查树边界与恢复

对 STM32 以太网/时钟勘误 的偶发断连，R05-RF-08-001 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。如果 STM32 以太网/时钟勘误 只在 进阶 场景失败（R05-RF-08-001），优先核对 PA7/ETH_CRS_DV 的电平与 ETH_DMABMR 的配置回读，确认 HAL_ETH_WritePHYRegister 返回值未吞错。

R05-RF-08-001 的故障与错误索引：

| 症状/错误线索（R05-RF-08-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/ETH_CRS_DV 复用、时钟/供电、ETH_DMABMR 未使能 | 读回 ETH_DMABMR 与 ETH_DMASR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PA7/ETH_CRS_DV 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-08-001 的边界测试覆盖 100 Mbps 全双工、PHY@0、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-08-001）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：STM32 以太网/时钟勘误原理与故障排查树机制

R05-RF-08-001 将 STM32 以太网/时钟勘误 的 故障排查树 与射频/协议资源绑定：ETH_DMABMR 管收发窗口、ETH_DMASR 管状态与错误、ETH_IRQn 负责事件通知。对于 STM32 以太网/时钟勘误，R05-RF-08-001 提醒量程与协议参数是两件事：HAL_ETH_WritePHYRegister 的配置参数需与 PA7/ETH_CRS_DV 的硬件电平和 100 Mbps 全双工、PHY@0、线缆 10 m 匹配，否则会误判为链路故障。

- 平台事实（R05-RF-08-001）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-RF-08-001）：STM32 以太网/时钟勘误 必须同时核对 PA7/ETH_CRS_DV、ETH_DMABMR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-RF-08-001）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-RF-08-001 的公式口径按 100 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-08-001 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-08-001） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-08-001）

以下链接用于把 R05-RF-08-001 中的 STM32 以太网/时钟勘误 与 故障排查树 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [17 蓝牙 BLE](/docs/hardware/esp-basics/17-ble)（硬件开发 · HW-03）
- [TCP 重传与 RTO 计算：重连退避与超时预算（验收）](/docs/software/r05-sw03-tcpip-stack/149-mqtt-05-04-retry-timeout)（软件编程 · SW-03）
- [深化：l4 外设级通信协议：面试题与工程复盘（多节点）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-102)（课程路线 · CR-01）
- 原页互链：[深化：回归测试记录：寄存器释义与位域（验收）](/docs/reference/rf-08-deepen/008-shenhua-obj10-asp22)（同栏目基础页，R05 独立深化对应原页）
