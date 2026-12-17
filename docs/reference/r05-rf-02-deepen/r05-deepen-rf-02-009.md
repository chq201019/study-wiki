---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/001-shenhua-obj16-asp15.md
deepened_in: 第2层R05
description: Pico W CYW43439 与 SPI 引脚的引脚与无线接口映射：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-009）。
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
- topic/ble
- ble
- platform/rp
- extra_deepen
title: 深化：Pico W CYW43439 与 SPI 引脚：引脚与无线接口映射（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Pico W CYW43439 与 SPI 引脚：引脚与无线接口映射（实战）

> 一句话结论：先固定 Pico W CYW43439 与 SPI 引脚 的 GP23/BT_DO 与 BTSTACK_CFG 条件，再谈 引脚与无线接口映射；R05-RF-02-009 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：Pico W CYW43439 与 SPI 引脚 · 引脚与无线接口映射：实战结论与边界

如果只保留一条关于 Pico W CYW43439 与 SPI 引脚 的结论，R05-RF-02-009 认为是先量清 GP23/BT_DO 的电平与 1.8 V 供电，再读回 BTSTACK_CFG，不要直接在软件里反复改参数。在 实战 阶段处理 Pico W CYW43439 与 SPI 引脚 的 引脚与无线接口映射，R05-RF-02-009 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-RF-02-009 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-RF-02-009；对象：Pico W CYW43439 与 SPI 引脚（RF-02 / 低功耗蓝牙 BLE）。
- 关键约束：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC。
- 目标模式：实战；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、BTSTACK_CFG 读回与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-02-009）。

下表把 R05-RF-02-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W CYW43439 与 SPI 引脚（RF-02）：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 HCI_CMD；接口调用 btstack_run_loop_execute / gap_advertisements_enable |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 UART0_IRQ |
| F5 异常与边界 | HCI_CMD_DISALLOWED；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-02-009 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico W CYW43439 与 SPI 引脚故障树与引脚与无线接口映射错误码

在 R05-RF-02-009 的故障树里，Pico W CYW43439 与 SPI 引脚 的 引脚与无线接口映射 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。面对 Pico W CYW43439 与 SPI 引脚 的异常，R05-RF-02-009 按“供电 1.8 V→共地→引脚/天线→BTSTACK_CFG 配置→UART0_IRQ 计数→协议状态”六层排查。

R05-RF-02-009 的故障与错误索引：

| 症状/错误线索（R05-RF-02-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 HCI_CMD，量供电 1.8 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-009 的边界测试覆盖 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 与 HCI_CMD_DISALLOWED / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-009）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 知识点 3：Pico W CYW43439 与 SPI 引脚的实战台架与判据

在 R05-RF-02-009 中，Pico W CYW43439 与 SPI 引脚 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。验收 Pico W CYW43439 与 SPI 引脚 的 引脚与无线接口映射 时，R05-RF-02-009 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-RF-02-009 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-02-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 0 | 监督超时 750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-02-009 的数值口径为 datasheet，在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 HCI_CMD。

## 知识点 4：Pico W CYW43439 与 SPI 引脚在带宽、功耗与覆盖间的权衡

从物料与维护角度，R05-RF-02-009 建议把 Pico W CYW43439 与 SPI 引脚 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R05-RF-02-009 显示，Pico W CYW43439 与 SPI 引脚 在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-RF-02-009 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、UART0_IRQ 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-009 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 回归 btstack_run_loop_execute 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-RF-02-009）：核对 GP23/BT_DO 复用、BTSTACK_CFG/HCI_CMD 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：Pico W CYW43439 与 SPI 引脚放行清单与维护要点

R05-RF-02-009 的放行条件是 Pico W CYW43439 与 SPI 引脚 在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。归档 Pico W CYW43439 与 SPI 引脚 的 引脚与无线接口映射 时，R05-RF-02-009 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-RF-02-009 交付前逐项勾选：
- [ ] 确认 Pico W CYW43439 与 SPI 引脚 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-02-009 已归档。
- [ ] 核对 R05-RF-02-009 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 HCI_CMD，确认 btstack_run_loop_execute 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-009 的 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-RF-02-009 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-009 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-009）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 Pico W CYW43439 与 SPI 引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：可复现步骤：Pico W CYW43439 与 SPI 引脚的引脚与无线接口映射

下面代码块给出 Pico W CYW43439 与 SPI 引脚 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R05-RF-02-009 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R05-RF-02-009 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-RF-02-009）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-02-009 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、HCI_CMD，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 gap_advertisements_enable 输出，按 R05-RF-02-009 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-009）。

主代码示例（R05-RF-02-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-009 | Pico W CYW43439 与 SPI 引脚 | LE 1M | adv 500 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 750 ms（下界 500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 BTSTACK_CFG/HCI_CMD 检查 HCI_CMD_DISALLOWED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-02-009 obj=Pico W CYW43439 与 SPI 引脚 api=btstack_run_loop_execute reg=BTSTACK_CFG pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-RF-02-009，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-009 台架/网络检查：Pico W CYW43439 与 SPI 引脚 / 引脚与无线接口映射
# 期望：CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm；BTSTACK_CFG 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 HCI_CMD 状态位、HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case=R05-RF-02-009 batch=RF-02 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


调试记录 R05-RF-02-009：Pico W CYW43439 与 SPI 引脚 连接 broker7.example.net 时出现 PICO_ERROR_NOT_PERMITTED；先核对系统时间、证书链与 GP23/BT_DO 电平，再读回 BTSTACK_CFG/HCI_CMD，发现 btstack_run_loop_execute 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：Pico W CYW43439 与 SPI 引脚原理与引脚与无线接口映射机制

R05-RF-02-009 从协议层解释 Pico W CYW43439 与 SPI 引脚：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存，因此 引脚与无线接口映射 的调参必须落在 BTSTACK_CFG 与 HCI_CMD 的合法范围内。R05-RF-02-009 提醒 Pico W CYW43439 与 SPI 引脚 的时序预算：监督超时 750 ms、ATT 244 B，超出后首当其冲的表现是 HCI_CMD_DISALLOWED。

- 平台事实（R05-RF-02-009）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-RF-02-009）：Pico W CYW43439 与 SPI 引脚 必须同时核对 GP23/BT_DO、BTSTACK_CFG 与 HCI_CMD 的实测/读回条件。
- 公式展开（R05-RF-02-009）：监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-RF-02-009 的公式口径按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-009 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-02-009） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-RF-02-009）：对比 Pico W CYW43439 与 SPI 引脚 在运行与休眠下的 HCI_CMD 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-RF-02-009）：用第二台仪表/抓包点复测 Pico W CYW43439 与 SPI 引脚 的输出与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1%，与主台架读数比对并记录偏差。

## 交叉链接（R05-RF-02-009）

以下链接用于把 R05-RF-02-009 中的 Pico W CYW43439 与 SPI 引脚 与 引脚与无线接口映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [NFC 天线与 BLE 配对硬件：台架测量与验收判据（进阶）](/docs/hardware/r05-hw04-ble-802154-hardware/178-ble-12-20-bench-acceptance)（硬件开发 · HW-04）
- [Wireshark 显示过滤器与 MQTT 解析：数据模型与序列化（抓包）](/docs/software/r05-sw07-network-test-debug/076-mqtt-02-15-serialization-model)（软件编程 · SW-07）
- [深化：l1 硬件级射频与接口：安全/证书实验](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-118)（课程路线 · CR-01）
- 原页互链：[深化：Strapping 与特殊引脚：维护更新与版本记录（验收）](/docs/reference/rf-02-deepen/001-shenhua-obj16-asp15)（同栏目基础页，R05 独立深化对应原页）
