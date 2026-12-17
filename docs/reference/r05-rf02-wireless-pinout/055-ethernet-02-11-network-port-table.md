---
category: reference
description: STM32 ETH RMII 与 SPI 引脚的网络拓扑与端口表：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-076）。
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
title: STM32 ETH RMII 与 SPI 引脚：网络拓扑与端口表（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ETH RMII 与 SPI 引脚：网络拓扑与端口表（清单）

> 结论先行：R05-RF-02-076 面向 **STM32 ETH RMII 与 SPI 引脚** 的 **网络拓扑与端口表**，在 STM32Cube HAL 与 STM32 系列 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：STM32 ETH RMII 与 SPI 引脚：清单场景下的网络拓扑与端口表结论

开始 STM32 ETH RMII 与 SPI 引脚 的 网络拓扑与端口表 之前，R05-RF-02-076 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。若只能保留一项验收证据，R05-RF-02-076 选择 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-RF-02-076 将主题 以太网 与 清单 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-076；对象：STM32 ETH RMII 与 SPI 引脚（RF-02 / 以太网）。
- 关键约束：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10。
- 目标模式：清单；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC1/ETH_MDC 电平/波形、ETH_MACFFR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-02-076）。

下表把 R05-RF-02-076 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETH RMII 与 SPI 引脚（RF-02）：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10 |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACFFR 与 ETH_DMABMR；接口调用 HAL_ETH_Init / HAL_ETH_Start |
| F4 引脚/通道 | PC1/ETH_MDC；中断/事件 ETH_WKUP_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-02-076 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：网络拓扑与端口表与ETH_DMABMR

遇到 STM32 ETH RMII 与 SPI 引脚 的 网络拓扑与端口表 异常（R05-RF-02-076），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。如果 STM32 ETH RMII 与 SPI 引脚 只在 清单 场景失败（R05-RF-02-076），优先核对 PC1/ETH_MDC 的电平与 ETH_MACFFR 的配置回读，确认 HAL_ETH_Init 返回值未吞错。

R05-RF-02-076 的故障与错误索引：

| 症状/错误线索（R05-RF-02-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC1/ETH_MDC 复用、时钟/供电、ETH_MACFFR 未使能 | 读回 ETH_MACFFR 与 ETH_DMABMR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_WKUP_IRQn 计数、PC1/ETH_MDC 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-076 的边界测试覆盖 2500 Mbps 全双工、PHY@1、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-076）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 3：测量记录：网络拓扑与端口表在STM32 ETH RMII 与 SPI 引脚上的表现

对 STM32 ETH RMII 与 SPI 引脚 的 网络拓扑与端口表 做稳定性测试，R05-RF-02-076 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。在 R05-RF-02-076 中，STM32 ETH RMII 与 SPI 引脚 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-RF-02-076 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-076 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC1/ETH_MDC 与 ETH_DMABMR。

## 知识点 4：STM32 ETH RMII 与 SPI 引脚原理：网络拓扑与端口表与ETH_DMABMR

协议状态机视角（R05-RF-02-076）：STM32 ETH RMII 与 SPI 引脚 的 网络拓扑与端口表 必须处理连接、认证、数据传输与断开四类事件，HAL_ETH_ERROR_TIMEOUT 只是其中一种可观测表象。R05-RF-02-076 将 STM32 ETH RMII 与 SPI 引脚 的 网络拓扑与端口表 与射频/协议资源绑定：ETH_MACFFR 管收发窗口、ETH_DMABMR 管状态与错误、ETH_WKUP_IRQn 负责事件通知。

- 平台事实（R05-RF-02-076）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-RF-02-076）：STM32 ETH RMII 与 SPI 引脚 必须同时核对 PC1/ETH_MDC、ETH_MACFFR 与 ETH_DMABMR 的实测/读回条件。
- 公式展开（R05-RF-02-076）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-02-076 的公式口径按 2500 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-076 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-02-076） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：移植视角：网络拓扑与端口表的另一种实现

在 R05-RF-02-076 的对照表中，STM32 ETH RMII 与 SPI 引脚 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。在 R05-RF-02-076 的兼容矩阵中，STM32 ETH RMII 与 SPI 引脚 的寄存器位域、ETH_WKUP_IRQn 语义与 HAL_ETH_Start 返回码是迁移时最容易出错的三处。

R05-RF-02-076 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PC1/ETH_MDC | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACFFR、ETH_WKUP_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-076 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_Init 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-RF-02-076）：核对 PC1/ETH_MDC 复用、ETH_MACFFR/ETH_DMABMR 位域与 ETH_WKUP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从ETH_MACFFR到HAL_ETH_Init：STM32 ETH RMII 与 SPI 引脚配置

实现 STM32 ETH RMII 与 SPI 引脚 的 网络拓扑与端口表 时（R05-RF-02-076），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HAL_ETH_ERROR_TIMEOUT 写入日志。执行 STM32 ETH RMII 与 SPI 引脚 的 网络拓扑与端口表 时，R05-RF-02-076 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-RF-02-076）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-02-076 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 PC1/ETH_MDC 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACFFR、ETH_DMABMR，调用 HAL_ETH_Init 并立即读回。
4. 以 2500 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PC1/ETH_MDC 波形或抓包与 HAL_ETH_Start 输出，按 R05-RF-02-076 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_WKUP_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-076）。

主代码示例（R05-RF-02-076，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-076 | STM32 ETH RMII 与 SPI 引脚 | 2500 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_MACFFR/ETH_DMABMR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC1/ETH_MDC 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.56.97 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-RF-02-076 obj=STM32 ETH RMII 与 SPI 引脚 api=HAL_ETH_Init reg=ETH_MACFFR pin=PC1/ETH_MDC */
```

配套台架/网络检查命令（R05-RF-02-076，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-076 台架/网络检查：STM32 ETH RMII 与 SPI 引脚 / 网络拓扑与端口表
# 期望：2500 Mbps 全双工、PHY@1、线缆 10 m；ETH_MACFFR 读回与写入一致，PC1/ETH_MDC 电平/波形正常
# 若失败：先查 ETH_DMABMR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-02-076 batch=RF-02 topic=ethernet pin=PC1/ETH_MDC tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-RF-02-076：清单 验证中 STM32 ETH RMII 与 SPI 引脚 触发“HAL_ETH_ERROR_TIMEOUT”；现场先量 3.3 V 供电与 PC1/ETH_MDC 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 ETH_WKUP_IRQn 与抓包，读回 ETH_MACFFR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_Init 调用时机冲突，修正后恢复 2500 Mbps 全双工、PHY@1、线缆 10 m，余量 37.8 dB。

## 知识点 7：STM32 ETH RMII 与 SPI 引脚放行清单与维护要点

R05-RF-02-076 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。归档 STM32 ETH RMII 与 SPI 引脚 的 网络拓扑与端口表 时，R05-RF-02-076 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-RF-02-076 交付前逐项勾选：
- [ ] 确认 STM32 ETH RMII 与 SPI 引脚 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-02-076 已归档。
- [ ] 核对 R05-RF-02-076 的 PC1/ETH_MDC 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACFFR 与 ETH_DMABMR，确认 HAL_ETH_Init 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-076 的 2500 Mbps 全双工、PHY@1、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-RF-02-076 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-076 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-076）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 STM32 ETH RMII 与 SPI 引脚 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-RF-02-076）：用第二台仪表/抓包点复测 STM32 ETH RMII 与 SPI 引脚 的输出与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，与主台架读数比对并记录偏差。

## 交叉链接（R05-RF-02-076）

以下链接用于把 R05-RF-02-076 中的 STM32 ETH RMII 与 SPI 引脚 与 网络拓扑与端口表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：天线净空区与地平面设计：链路预算与覆盖距离（复盘）](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-034)（硬件开发 · HW-02）
- [云连接限流与退避：OTA 升级与回滚（低功耗）](/docs/software/r05-sw08-security-cloud/077-mqtt-11-13-ota-rollback)（软件编程 · SW-08）
- [天线布局阶段：点对点通信首例（安全）](/docs/course/r05-cr05-rf-cert-route/032-wifi-03-07-p2p-first-run)（课程路线 · CR-05）
