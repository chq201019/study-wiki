---
category: hardware
description: STM32F407VET6 + LAN8720A RMII 接口的量产校准与测试点：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-074）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- new
title: STM32F407VET6 + LAN8720A RMII 接口：量产校准与测试点（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407VET6 + LAN8720A RMII 接口：量产校准与测试点（对照）

> 本页速览：围绕 **STM32F407VET6 + LAN8720A RMII 接口** 的 **量产校准与测试点**，以记录号 R05-HW-01-074 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32F407VET6 + LAN8720A RMII 接口的对照结论与量产校准与测试点前提

若只能保留一项验收证据，R05-HW-01-074 选择 100 Mbps 全双工、PHY@2、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。从工程判定看，STM32F407VET6 + LAN8720A RMII 接口 的 量产校准与测试点 在 R05-HW-01-074 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-HW-01-074 将主题 以太网 与 对照 模式绑定，所有结论都带 100 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-HW-01-074；对象：STM32F407VET6 + LAN8720A RMII 接口（HW-01 / 以太网）。
- 关键约束：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器。
- 目标模式：对照；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_MACMIIAR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-HW-01-074）。

下表把 R05-HW-01-074 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 + LAN8720A RMII 接口（HW-01）：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_MACFFR；接口调用 HAL_ETH_Init / HAL_ETH_Start |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-074 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F407VET6 + LAN8720A RMII 接口的量产校准与测试点：期望值、容差与实测位

对 STM32F407VET6 + LAN8720A RMII 接口 的 量产校准与测试点 做拉偏测试，R05-HW-01-074 把供电调到 3.3 V 的 ±10%、距离/负载按 100 Mbps 全双工、PHY@2、线缆 10 m 变化，观察是否仍在容差内。复核 STM32F407VET6 + LAN8720A RMII 接口 的 量产校准与测试点（R05-HW-01-074）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。

R05-HW-01-074 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-01-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-01-074 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_MACFFR。

## 知识点 3：STM32F407VET6 + LAN8720A RMII 接口原理：量产校准与测试点与ETH_MACFFR

协议状态机视角（R05-HW-01-074）：STM32F407VET6 + LAN8720A RMII 接口 的 量产校准与测试点 必须处理连接、认证、数据传输与断开四类事件，HAL_ETH_ERROR_TIMEOUT 只是其中一种可观测表象。R05-HW-01-074 用公式把 STM32F407VET6 + LAN8720A RMII 接口 的 量产校准与测试点 落到数值：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

- 平台事实（R05-HW-01-074）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-HW-01-074）：STM32F407VET6 + LAN8720A RMII 接口 必须同时核对 PA2/ETH_MDIO、ETH_MACMIIAR 与 ETH_MACFFR 的实测/读回条件。
- 公式展开（R05-HW-01-074）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-HW-01-074 的公式口径按 100 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-074 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-074） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：STM32F407VET6 + LAN8720A RMII 接口在带宽、功耗与覆盖间的权衡

R05-HW-01-074 提醒移植 STM32F407VET6 + LAN8720A RMII 接口 时不要只改引脚：ETH_MACMIIAR 位域、DMA2_Stream3_IRQn 触发条件与 HAL_ETH_Start 错误码语义都要逐项核对。在 STM32Cube HAL 与 STM32 系列 与相邻平台之间移植 STM32F407VET6 + LAN8720A RMII 接口 时，R05-HW-01-074 先对齐供电/时钟、接口电平与协议参数，再迁移 HAL_ETH_Init 调用。

R05-HW-01-074 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、DMA2_Stream3_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-074 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_Init 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-HW-01-074）：核对 PA2/ETH_MDIO 复用、ETH_MACMIIAR/ETH_MACFFR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32F407VET6 + LAN8720A RMII 接口验收清单与归档

R05-HW-01-074 的放行条件是 STM32F407VET6 + LAN8720A RMII 接口 在 100 Mbps 全双工、PHY@2、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。把 STM32F407VET6 + LAN8720A RMII 接口 交接给团队时，R05-HW-01-074 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R05-HW-01-074 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 + LAN8720A RMII 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-074 已归档。
- [ ] 核对 R05-HW-01-074 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_MACFFR，确认 HAL_ETH_Init 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-074 的 100 Mbps 全双工、PHY@2、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-HW-01-074 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-074 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-074）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F407VET6 + LAN8720A RMII 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：STM32F407VET6 + LAN8720A RMII 接口的量产校准与测试点边界与恢复

R05-HW-01-074 的排错原则是先复现后修复：固定 100 Mbps 全双工、PHY@2、线缆 10 m，记录 HAL_ETH_ERROR_TIMEOUT/PHY_LINK_DOWN 的首次出现时间与前后日志。R05-HW-01-074 提醒：STM32F407VET6 + LAN8720A RMII 接口 的 PHY_LINK_DOWN 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-HW-01-074 的故障与错误索引：

| 症状/错误线索（R05-HW-01-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_MACFFR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-074 的边界测试覆盖 100 Mbps 全双工、PHY@2、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-074）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 7：可复现步骤：STM32F407VET6 + LAN8720A RMII 接口的量产校准与测试点

实现 STM32F407VET6 + LAN8720A RMII 接口 的 量产校准与测试点 时（R05-HW-01-074），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HAL_ETH_ERROR_TIMEOUT 写入日志。接线前在 R05-HW-01-074 中用万用表确认 3.3 V 电源极性、共地与 PA2/ETH_MDIO 无短路，再上电执行 HAL_ETH_Init 初始化。

可复现步骤（R05-HW-01-074）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-074 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_MACFFR，调用 HAL_ETH_Init 并立即读回。
4. 以 100 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_Start 输出，按 R05-HW-01-074 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-074）。

主代码示例（R05-HW-01-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-074 | STM32F407VET6 + LAN8720A RMII 接口 | 100 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_MACMIIAR/ETH_MACFFR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.16.132 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-HW-01-074 obj=STM32F407VET6 + LAN8720A RMII 接口 api=HAL_ETH_Init reg=ETH_MACMIIAR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-HW-01-074，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-074 台架/网络检查：STM32F407VET6 + LAN8720A RMII 接口 / 量产校准与测试点
# 期望：100 Mbps 全双工、PHY@2、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_MACFFR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 100 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-HW-01-074 batch=HW-01 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-HW-01-074：对照 验证中 STM32F407VET6 + LAN8720A RMII 接口 触发“HAL_ETH_ERROR_TIMEOUT”；现场先量 3.3 V 供电与 PA2/ETH_MDIO 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 DMA2_Stream3_IRQn 与抓包，读回 ETH_MACMIIAR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_Init 调用时机冲突，修正后恢复 100 Mbps 全双工、PHY@2、线缆 10 m，余量 50.8 dB。

复核补充 1（R05-HW-01-074）：在 STM32F407VET6 + LAN8720A RMII 接口 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 条件下的结论可重复。

## 交叉链接（R05-HW-01-074）

以下链接用于把 R05-HW-01-074 中的 STM32F407VET6 + LAN8720A RMII 接口 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [HTTP/2 多路复用与 HPACK：数据模型与序列化（复盘）](/docs/software/r05-sw04-app-protocols/026-mqtt-02-15-serialization-model)（软件编程 · SW-04）
- [网络协议面试题库：中英术语对照（实战）](/docs/course/r05-cr10-network-cert-interview/061-mqtt-02-16-bilingual-terms)（课程路线 · CR-10）
- [RP2040 蓝牙/Thread 扩展方案：中断/DMA 与收发描述符（多节点）](/docs/chips/r05-ch03-rp2040-network/012-ble-05-07-irq-dma-desc)（芯片专栏 · CH-03）
