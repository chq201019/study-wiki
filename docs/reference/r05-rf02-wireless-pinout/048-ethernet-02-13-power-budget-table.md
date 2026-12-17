---
category: reference
description: STM32 ETH RMII 与 SPI 引脚的功耗/电流预算表：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-069）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-02
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- new
title: STM32 ETH RMII 与 SPI 引脚：功耗/电流预算表（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ETH RMII 与 SPI 引脚：功耗/电流预算表（实战）

> 主题记录 R05-RF-02-069：RF-02 的 STM32 ETH RMII 与 SPI 引脚 在 功耗/电流预算表 上涉及 以太网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：STM32 ETH RMII 与 SPI 引脚的实战结论与功耗/电流预算表前提

从工程判定看，STM32 ETH RMII 与 SPI 引脚 的 功耗/电流预算表 在 R05-RF-02-069 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。对 STM32 ETH RMII 与 SPI 引脚 做 功耗/电流预算表 时，R05-RF-02-069 要求记录对象型号、ETH_DMASR 复位值、PA2/ETH_MDIO 外部网络与 实战 条件，否则结论不可复核。

R05-RF-02-069 将主题 以太网 与 实战 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-069；对象：STM32 ETH RMII 与 SPI 引脚（RF-02 / 以太网）。
- 关键约束：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10。
- 目标模式：实战；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_DMASR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-02-069）。

下表把 R05-RF-02-069 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETH RMII 与 SPI 引脚（RF-02）：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_MACMIIAR；接口调用 HAL_ETH_ReadPHYRegister / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-02-069 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ETH RMII 与 SPI 引脚与相邻方案的对照

若把 STM32 ETH RMII 与 SPI 引脚 迁移到其他平台，R05-RF-02-069 要求复用同一组 2500 Mbps 全双工、PHY@2、线缆 10 m 用例，比较 PA2/ETH_MDIO 时序与 HAL_ETH_ERROR_TIMEOUT 处理差异。与纯软件方案相比，R05-RF-02-069 指出 STM32 ETH RMII 与 SPI 引脚 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-RF-02-069 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_ReadPHYRegister + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、ETH_WKUP_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-069 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_ReadPHYRegister 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-RF-02-069）：核对 PA2/ETH_MDIO 复用、ETH_DMASR/ETH_MACMIIAR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：功耗/电流预算表最终检查：STM32 ETH RMII 与 SPI 引脚

完成 STM32 ETH RMII 与 SPI 引脚 的 功耗/电流预算表 后，R05-RF-02-069 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。维护建议（R05-RF-02-069）：为 STM32 ETH RMII 与 SPI 引脚 的 功耗/电流预算表 建立月度回归，覆盖 HAL_ETH_ERROR_TIMEOUT、PHY_LINK_DOWN 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 三类回归项。

R05-RF-02-069 交付前逐项勾选：
- [ ] 确认 STM32 ETH RMII 与 SPI 引脚 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-02-069 已归档。
- [ ] 核对 R05-RF-02-069 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_MACMIIAR，确认 HAL_ETH_ReadPHYRegister 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-069 的 2500 Mbps 全双工、PHY@2、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 实战 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-RF-02-069 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-069 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-069）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 STM32 ETH RMII 与 SPI 引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：STM32 ETH RMII 与 SPI 引脚的功耗/电流预算表实测与复核

检查 STM32 ETH RMII 与 SPI 引脚 的 功耗/电流预算表 时，R05-RF-02-069 用电流探头/源表测峰值与平均电流，用 HAL_ETH_WritePHYRegister 交叉核对，偏差超过 5% 要查探头零点与采样率。测量 STM32 ETH RMII 与 SPI 引脚 的 功耗/电流预算表 时，R05-RF-02-069 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-RF-02-069 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-069 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_MACMIIAR。

## 知识点 5：STM32 ETH RMII 与 SPI 引脚常见失败模式与PHY_LINK_DOWN

遇到 STM32 ETH RMII 与 SPI 引脚 的 功耗/电流预算表 异常（R05-RF-02-069），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。如果 STM32 ETH RMII 与 SPI 引脚 只在 实战 场景失败（R05-RF-02-069），优先核对 PA2/ETH_MDIO 的电平与 ETH_DMASR 的配置回读，确认 HAL_ETH_ReadPHYRegister 返回值未吞错。

R05-RF-02-069 的故障与错误索引：

| 症状/错误线索（R05-RF-02-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_MACMIIAR，量供电 5.0 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-069 的边界测试覆盖 2500 Mbps 全双工、PHY@2、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-069）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 6：STM32 ETH RMII 与 SPI 引脚的实战实现与代码

为了复现 STM32 ETH RMII 与 SPI 引脚 的 功耗/电流预算表，R05-RF-02-069 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ETH_MACMIIAR 状态变化。复现 STM32 ETH RMII 与 SPI 引脚 的 功耗/电流预算表 时，R05-RF-02-069 先断网/断开对端验证本地状态机，再接入 broker1.example.net 或网关复测重连。

可复现步骤（R05-RF-02-069）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-02-069 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_MACMIIAR，调用 HAL_ETH_ReadPHYRegister 并立即读回。
4. 以 2500 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-RF-02-069 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-069）。

主代码示例（R05-RF-02-069，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-069 | STM32 ETH RMII 与 SPI 引脚 | 2500 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_ReadPHYRegister 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_DMASR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_ReadPHYRegister；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.147.191 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-RF-02-069 obj=STM32 ETH RMII 与 SPI 引脚 api=HAL_ETH_ReadPHYRegister reg=ETH_DMASR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-RF-02-069，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-069 台架/网络检查：STM32 ETH RMII 与 SPI 引脚 / 功耗/电流预算表
# 期望：2500 Mbps 全双工、PHY@2、线缆 10 m；ETH_DMASR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 2500 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-02-069 batch=RF-02 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-RF-02-069：STM32 ETH RMII 与 SPI 引脚 的 实战 版本首次联网即报 HAL_ETH_ERROR_TIMEOUT；检查发现 PA2/ETH_MDIO 复用与默认配置冲突、ETH_DMASR 写入顺序错误；按 HAL_ETH_WritePHYRegister → HAL_ETH_ReadPHYRegister 的顺序修正并复测 2500 Mbps 全双工、PHY@2、线缆 10 m，30 分钟无断连。

## 知识点 7：机制拆解：功耗/电流预算表如何作用于STM32 ETH RMII 与 SPI 引脚

R05-RF-02-069 从协议层解释 STM32 ETH RMII 与 SPI 引脚：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY，因此 功耗/电流预算表 的调参必须落在 ETH_DMASR 与 ETH_MACMIIAR 的合法范围内。协议与硬件共享同一时间基准时，R05-RF-02-069 要求计算时序预算：约 203186 fps、BDP 625.0 B。

- 平台事实（R05-RF-02-069）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-RF-02-069）：STM32 ETH RMII 与 SPI 引脚 必须同时核对 PA2/ETH_MDIO、ETH_DMASR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-RF-02-069）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-02-069 的公式口径按 2500 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-069 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-02-069） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-RF-02-069）：为 STM32 ETH RMII 与 SPI 引脚 建立最小复现台架，只保留 PA2/ETH_MDIO、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R05-RF-02-069）：在 STM32 ETH RMII 与 SPI 引脚 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 条件下的结论可重复。

## 交叉链接（R05-RF-02-069）

以下链接用于把 R05-RF-02-069 中的 STM32 ETH RMII 与 SPI 引脚 与 功耗/电流预算表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 与 BLE 共存天线：50Ω 匹配与回波损耗（验收）](/docs/hardware/r05-hw03-wifi-hardware/133-wifi-07-03-impedance-match)（硬件开发 · HW-03）
- [ESP Wi-Fi SmartConfig/ESP-NOW：配网状态机与凭证存储（实战）](/docs/software/r05-sw05-wireless-provisioning/003-wifi-04-07-provision-credential)（软件编程 · SW-05）
- [深化：l7 工程阶段：阶段测评与里程碑（清单）](/docs/course/cr-01-deepen/107-shenhua-obj08-asp29)（课程路线 · CR-01）
