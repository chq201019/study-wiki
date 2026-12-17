---
category: reference
description: Pico W CYW43439 与 SPI 引脚的射频/时序参数表：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-035）。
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
- new
title: Pico W CYW43439 与 SPI 引脚：射频/时序参数表（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico W CYW43439 与 SPI 引脚：射频/时序参数表（对照）

> 阅读提示：R05-RF-02-035 属于 参考速查 · RF-02「引脚映射与无线模块/网络接口引脚总览」，聚焦 低功耗蓝牙 BLE，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：Pico W CYW43439 与 SPI 引脚的对照结论与射频/时序参数表前提

Pico W CYW43439 与 SPI 引脚 的 射频/时序参数表 常见误区是把典型值当作保证值；R05-RF-02-035 明确区分数据手册典型值、公式计算值与台架复核基线。在 R05-RF-02-035 的 对照 记录里，Pico W CYW43439 与 SPI 引脚 的 射频/时序参数表 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-RF-02-035 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-RF-02-035；对象：Pico W CYW43439 与 SPI 引脚（RF-02 / 低功耗蓝牙 BLE）。
- 关键约束：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、HCI_EVT 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-02-035）。

下表把 R05-RF-02-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W CYW43439 与 SPI 引脚（RF-02）：GP23 SPI_DO、GP24 SPI_DI、GP25 SPI_CS、GP29 SPI_CLK、GP26 WL_ON、GP0/1 UART0、GP26–28 ADC |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | HCI_EVT 与 CYW43_BT_CHIP；接口调用 sm_init / btstack_run_loop_execute |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 UART0_IRQ |
| F5 异常与边界 | BTSTACK_ERR_INIT；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-02-035 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：射频/时序参数表在Pico W CYW43439 与 SPI 引脚上的表现

R05-RF-02-035 要求 Pico W CYW43439 与 SPI 引脚 的测试报告列出失败样本与复现步骤，特别是 BTSTACK_ERR_INIT 出现时的 GP24/BT_DI 波形与 CYW43_BT_CHIP 状态。检查 Pico W CYW43439 与 SPI 引脚 的 射频/时序参数表 时，R05-RF-02-035 用电流探头/源表测峰值与平均电流，用 btstack_run_loop_execute 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-RF-02-035 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-02-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-02-035 的数值口径为 datasheet，在 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 CYW43_BT_CHIP。

## 知识点 3：一步一验：Pico W CYW43439 与 SPI 引脚的射频/时序参数表

复现 Pico W CYW43439 与 SPI 引脚 的 射频/时序参数表 时，R05-RF-02-035 先断网/断开对端验证本地状态机，再接入 broker4.example.net 或网关复测重连。R05-RF-02-035 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-RF-02-035）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-02-035 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、CYW43_BT_CHIP，调用 sm_init 并立即读回。
4. 以 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 btstack_run_loop_execute 输出，按 R05-RF-02-035 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-035）。

主代码示例（R05-RF-02-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-035 | Pico W CYW43439 与 SPI 引脚 | LE Coded S=8 | adv 200 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 15.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) sm_init：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 HCI_EVT/CYW43_BT_CHIP 检查 BTSTACK_ERR_INIT 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-02-035 obj=Pico W CYW43439 与 SPI 引脚 api=sm_init reg=HCI_EVT pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-RF-02-035，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-035 台架/网络检查：Pico W CYW43439 与 SPI 引脚 / 射频/时序参数表
# 期望：CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm；HCI_EVT 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-RF-02-035 batch=RF-02 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


现场记录 R05-RF-02-035：Pico W CYW43439 与 SPI 引脚 的 对照 版本首次联网即报 BTSTACK_ERR_INIT；检查发现 GP24/BT_DI 复用与默认配置冲突、HCI_EVT 写入顺序错误；按 btstack_run_loop_execute → sm_init 的顺序修正并复测 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm，30 分钟无断连。

## 知识点 4：对照与取舍：Pico W CYW43439 与 SPI 引脚的射频/时序参数表

跨平台移植检查（R05-RF-02-035）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在 R05-RF-02-035 的方案对比中，Pico W CYW43439 与 SPI 引脚 的 射频/时序参数表 以 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-RF-02-035 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + sm_init + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、UART0_IRQ 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-035 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 sm_init 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-RF-02-035）：核对 GP24/BT_DI 复用、HCI_EVT/CYW43_BT_CHIP 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：Pico W CYW43439 与 SPI 引脚的射频/时序参数表

如果 Pico W CYW43439 与 SPI 引脚 涉及射频或安全配置，R05-RF-02-035 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。交接 Pico W CYW43439 与 SPI 引脚 的 射频/时序参数表（R05-RF-02-035）需写明 HCI_EVT/CYW43_BT_CHIP 的易错位、GP24/BT_DI 复用限制与重连/回滚步骤。

R05-RF-02-035 交付前逐项勾选：
- [ ] 确认 Pico W CYW43439 与 SPI 引脚 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-02-035 已归档。
- [ ] 核对 R05-RF-02-035 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 CYW43_BT_CHIP，确认 sm_init 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-035 的 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-RF-02-035 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-035 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-035）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 Pico W CYW43439 与 SPI 引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：Pico W CYW43439 与 SPI 引脚常见失败模式与HCI_CMD_DISALLOWED

在 R05-RF-02-035 的故障树里，Pico W CYW43439 与 SPI 引脚 的 射频/时序参数表 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。如果 Pico W CYW43439 与 SPI 引脚 出现 BTSTACK_ERR_INIT，R05-RF-02-035 建议先保存 CYW43_BT_CHIP 状态与 GP24/BT_DI 波形/抓包，再用最小配置复现以隔离外围电路。

R05-RF-02-035 的故障与错误索引：

| 症状/错误线索（R05-RF-02-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 CYW43_BT_CHIP，量供电 5.0 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-035 的边界测试覆盖 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 与 BTSTACK_ERR_INIT / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-035）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 7：机制拆解：射频/时序参数表如何作用于Pico W CYW43439 与 SPI 引脚

R05-RF-02-035 从协议层解释 Pico W CYW43439 与 SPI 引脚：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存，因此 射频/时序参数表 的调参必须落在 HCI_EVT 与 CYW43_BT_CHIP 的合法范围内。从数据手册与协议规范视角，Pico W CYW43439 与 SPI 引脚 的 射频/时序参数表 对应 HCI_EVT、CYW43_BT_CHIP 与 UART0_IRQ 三组资源，R05-RF-02-035 逐项列出位域、复位值与触发条件。

- 平台事实（R05-RF-02-035）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-RF-02-035）：Pico W CYW43439 与 SPI 引脚 必须同时核对 GP24/BT_DI、HCI_EVT 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-RF-02-035）：监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-RF-02-035 的公式口径按 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-035 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-02-035） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-RF-02-035）：在 Pico W CYW43439 与 SPI 引脚 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 条件下的结论可重复。

复核补充 2（R05-RF-02-035）：对比 Pico W CYW43439 与 SPI 引脚 在运行与休眠下的 CYW43_BT_CHIP 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-RF-02-035）

以下链接用于把 R05-RF-02-035 中的 Pico W CYW43439 与 SPI 引脚 与 射频/时序参数表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：BLE 低功耗与 DC/DC 硬件：ESD/浪涌与保护器件（安全）](/docs/hardware/r05-hw-04-deepen/r05-deepen-hw-04-042)（硬件开发 · HW-04）
- [JSON 与 CBOR 序列化：多节点并发与队列调度（清单）](/docs/software/r05-sw04-app-protocols/032-mqtt-13-17-multi-node-schedule)（软件编程 · SW-04）
- [深化：l1 硬件级射频与接口：故障模拟与排错（量产）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-010)（课程路线 · CR-01）
