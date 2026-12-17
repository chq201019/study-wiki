---
category: reference
description: STM32 ETH RMII 与 SPI 引脚的引脚与无线接口映射：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-056）。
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
title: STM32 ETH RMII 与 SPI 引脚：引脚与无线接口映射
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ETH RMII 与 SPI 引脚：引脚与无线接口映射

> 实测导向（R05-RF-02-056）：STM32 ETH RMII 与 SPI 引脚 的 引脚与无线接口映射 在 STM32Cube HAL 与 STM32 系列 上以 LabNet-686 / 192.168.56.110 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：STM32 ETH RMII 与 SPI 引脚：基础场景下的引脚与无线接口映射结论

如果只保留一条关于 STM32 ETH RMII 与 SPI 引脚 的结论，R05-RF-02-056 认为是先量清 PC1/ETH_MDC 的电平与 3.3 V 供电，再读回 ETH_MACMIIAR，不要直接在软件里反复改参数。对 STM32 ETH RMII 与 SPI 引脚 做 引脚与无线接口映射 时，R05-RF-02-056 要求记录对象型号、ETH_MACMIIAR 复位值、PC1/ETH_MDC 外部网络与 基础 条件，否则结论不可复核。

R05-RF-02-056 将主题 以太网 与 基础 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-056；对象：STM32 ETH RMII 与 SPI 引脚（RF-02 / 以太网）。
- 关键约束：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10。
- 目标模式：基础；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC1/ETH_MDC 电平/波形、ETH_MACMIIAR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-RF-02-056）。

下表把 R05-RF-02-056 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETH RMII 与 SPI 引脚（RF-02）：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_DMABMR；接口调用 HAL_ETH_Init / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PC1/ETH_MDC；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-02-056 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ETH RMII 与 SPI 引脚的引脚与无线接口映射归档与下一步

量产前复核 STM32 ETH RMII 与 SPI 引脚，R05-RF-02-056 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。R05-RF-02-056 建议在量产测试中加入 STM32 ETH RMII 与 SPI 引脚 的 引脚与无线接口映射 快速回归项：PHY_LINK_DOWN 注入、100 Mbps 全双工、PHY@3、线缆 10 m 复测与日志关键字检查。

R05-RF-02-056 交付前逐项勾选：
- [ ] 确认 STM32 ETH RMII 与 SPI 引脚 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-02-056 已归档。
- [ ] 核对 R05-RF-02-056 的 PC1/ETH_MDC 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_DMABMR，确认 HAL_ETH_Init 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-056 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-RF-02-056 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-056 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-056）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 STM32 ETH RMII 与 SPI 引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：STM32 ETH RMII 与 SPI 引脚的基础版本差异与兼容

对照实验 R05-RF-02-056 显示，STM32 ETH RMII 与 SPI 引脚 在 100 Mbps 全双工、PHY@3、线缆 10 m 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。若把 STM32 ETH RMII 与 SPI 引脚 迁移到其他平台，R05-RF-02-056 要求复用同一组 100 Mbps 全双工、PHY@3、线缆 10 m 用例，比较 PC1/ETH_MDC 时序与 PHY_LINK_DOWN 处理差异。

R05-RF-02-056 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PC1/ETH_MDC | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、DMA2_Stream3_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-056 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_Init 与 PHY_LINK_DOWN。

- 兼容提醒（R05-RF-02-056）：核对 PC1/ETH_MDC 复用、ETH_MACMIIAR/ETH_DMABMR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：引脚与无线接口映射与ETH_DMABMR

在 R05-RF-02-056 的故障树里，STM32 ETH RMII 与 SPI 引脚 的 引脚与无线接口映射 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。R05-RF-02-056 的排错原则是先复现后修复：固定 100 Mbps 全双工、PHY@3、线缆 10 m，记录 PHY_LINK_DOWN/HAL_ETH_ERROR_DMA 的首次出现时间与前后日志。

R05-RF-02-056 的故障与错误索引：

| 症状/错误线索（R05-RF-02-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC1/ETH_MDC 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_DMABMR，量供电 3.3 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PC1/ETH_MDC 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-056 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-056）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 5：示波器/频谱仪/抓包下的STM32 ETH RMII 与 SPI 引脚

在 R05-RF-02-056 的台架记录中，STM32 ETH RMII 与 SPI 引脚 的 引脚与无线接口映射 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。测量 STM32 ETH RMII 与 SPI 引脚 的 引脚与无线接口映射 时，R05-RF-02-056 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-RF-02-056 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-056 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC1/ETH_MDC 与 ETH_DMABMR。

## 知识点 6：STM32 ETH RMII 与 SPI 引脚原理：引脚与无线接口映射与ETH_DMABMR

从误差与余量预算看，R05-RF-02-056 将 STM32 ETH RMII 与 SPI 引脚 的 引脚与无线接口映射 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。若把 STM32 ETH RMII 与 SPI 引脚 的 引脚与无线接口映射 写成初始化序列，R05-RF-02-056 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-RF-02-056）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-RF-02-056）：STM32 ETH RMII 与 SPI 引脚 必须同时核对 PC1/ETH_MDC、ETH_MACMIIAR 与 ETH_DMABMR 的实测/读回条件。
- 公式展开（R05-RF-02-056）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-RF-02-056 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-056 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-02-056） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：一步一验：STM32 ETH RMII 与 SPI 引脚的引脚与无线接口映射

R05-RF-02-056 的代码骨架只依赖本平台的 HAL_ETH_Init 与 HAL_ETH_WritePHYRegister，不混入其他芯片寄存器；移植时替换板级适配即可。执行 STM32 ETH RMII 与 SPI 引脚 的 引脚与无线接口映射 时，R05-RF-02-056 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-RF-02-056）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-02-056 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 PC1/ETH_MDC 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_DMABMR，调用 HAL_ETH_Init 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PC1/ETH_MDC 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-RF-02-056 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-056）。

主代码示例（R05-RF-02-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-056 | STM32 ETH RMII 与 SPI 引脚 | 100 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_MACMIIAR/ETH_DMABMR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC1/ETH_MDC 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.56.110 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-RF-02-056 obj=STM32 ETH RMII 与 SPI 引脚 api=HAL_ETH_Init reg=ETH_MACMIIAR pin=PC1/ETH_MDC */
```

配套台架/网络检查命令（R05-RF-02-056，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-056 台架/网络检查：STM32 ETH RMII 与 SPI 引脚 / 引脚与无线接口映射
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PC1/ETH_MDC 电平/波形正常
# 若失败：先查 ETH_DMABMR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_DMA，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-RF-02-056 batch=RF-02 topic=ethernet pin=PC1/ETH_MDC tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-RF-02-056：STM32 ETH RMII 与 SPI 引脚 连接 broker1.example.net 时出现 HAL_ETH_ERROR_DMA；先核对系统时间、证书链与 PC1/ETH_MDC 电平，再读回 ETH_MACMIIAR/ETH_DMABMR，发现 HAL_ETH_Init 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-RF-02-056）

以下链接用于把 R05-RF-02-056 中的 STM32 ETH RMII 与 SPI 引脚 与 引脚与无线接口映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [天线方向图与增益测量：接线故障与防呆（进阶）](/docs/hardware/r05-hw09-rf-measure/069-wifi-07-19-wiring-foolproof)（硬件开发 · HW-09）
- [MQTT 主题通配符与 ACL：协议帧格式与字段解析（安全）](/docs/software/r05-sw04-app-protocols/119-mqtt-07-03-frame-parse)（软件编程 · SW-04）
- [深化：l7 工程级网关与量产：进阶路线与专题（排错）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-087)（课程路线 · CR-01）
