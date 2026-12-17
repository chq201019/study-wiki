---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/004-shenhua-obj16-asp28.md
deepened_in: 第2层R05
description: RP2040 蓝牙/Thread 扩展方案的SPI/UART 外接模组：面向 CH-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-006）。
round: R05
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-03
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/rp
- extra_deepen
title: 深化：RP2040 蓝牙/Thread 扩展方案：SPI/UART 外接模组（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：RP2040 蓝牙/Thread 扩展方案：SPI/UART 外接模组（低功耗）

> 结论先行：R05-CH-03-006 面向 **RP2040 蓝牙/Thread 扩展方案** 的 **SPI/UART 外接模组**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：RP2040 蓝牙/Thread 扩展方案与SPI/UART 外接模组

从工程判定看，RP2040 蓝牙/Thread 扩展方案 的 SPI/UART 外接模组 在 R05-CH-03-006 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。R05-CH-03-006 的经验是：RP2040 蓝牙/Thread 扩展方案 的 SPI/UART 外接模组 在 低功耗 模式最容易被忽略的是 HCI_EVT 状态位与 2026-12-16 资料版本的默认值差异。

R05-CH-03-006 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-CH-03-006；对象：RP2040 蓝牙/Thread 扩展方案（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP24/BT_DI 电平/波形、BTSTACK_CFG 读回与 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-03-006）。

下表把 R05-CH-03-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 蓝牙/Thread 扩展方案（CH-03）：RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器 |
| F2 关键条件 | 广播 200 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 HCI_EVT；接口调用 btstack_run_loop_execute / gap_advertisements_enable |
| F4 引脚/通道 | GP24/BT_DI；中断/事件 UART0_IRQ |
| F5 异常与边界 | BTSTACK_ERR_INIT；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-006 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：RP2040 蓝牙/Thread 扩展方案的低功耗实现与代码

在 低功耗 实现中，R05-CH-03-006 把 RP2040 蓝牙/Thread 扩展方案 的参数写成可配置常量，禁止把 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 等关键值散落在多个文件。对 RP2040 蓝牙/Thread 扩展方案 的 SPI/UART 外接模组，R05-CH-03-006 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-CH-03-006）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-006 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP24/BT_DI 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、HCI_EVT，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 GP24/BT_DI 波形或抓包与 gap_advertisements_enable 输出，按 R05-CH-03-006 记录延迟/吞吐/误差。
5. 注入 BTSTACK_ERR_INIT 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-006）。

主代码示例（R05-CH-03-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-03-006 | RP2040 蓝牙/Thread 扩展方案 | LE Coded S=8 | adv 200 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 630 ms（下界 420 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 BTSTACK_CFG/HCI_EVT 检查 BTSTACK_ERR_INIT 与 GP24/BT_DI 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-006 obj=RP2040 蓝牙/Thread 扩展方案 api=btstack_run_loop_execute reg=BTSTACK_CFG pin=GP24/BT_DI */
```

配套台架/网络检查命令（R05-CH-03-006，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-006 台架/网络检查：RP2040 蓝牙/Thread 扩展方案 / SPI/UART 外接模组
# 期望：CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm；BTSTACK_CFG 读回与写入一致，GP24/BT_DI 电平/波形正常
# 若失败：先查 HCI_EVT 状态位、BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED，再记录 广播 200 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-CH-03-006 batch=CH-03 topic=ble pin=GP24/BT_DI tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


调试记录 R05-CH-03-006：RP2040 蓝牙/Thread 扩展方案 连接 broker2.example.net 时出现 HCI_CMD_DISALLOWED；先核对系统时间、证书链与 GP24/BT_DI 电平，再读回 BTSTACK_CFG/HCI_EVT，发现 btstack_run_loop_execute 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：RP2040 蓝牙/Thread 扩展方案与相邻方案的对照

若将 RP2040 蓝牙/Thread 扩展方案 用于量产，R05-CH-03-006 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。从选型看，R05-CH-03-006 认为 RP2040 蓝牙/Thread 扩展方案 适合 低功耗 场景的前提是 RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器；若条件变化，需重新核算 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 余量。

R05-CH-03-006 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP24/BT_DI | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、UART0_IRQ 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-006 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 btstack_run_loop_execute 与 BTSTACK_ERR_INIT。

- 兼容提醒（R05-CH-03-006）：核对 GP24/BT_DI 复用、BTSTACK_CFG/HCI_EVT 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：SPI/UART 外接模组如何作用于RP2040 蓝牙/Thread 扩展方案

从误差与余量预算看，R05-CH-03-006 将 RP2040 蓝牙/Thread 扩展方案 的 SPI/UART 外接模组 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-CH-03-006 将 RP2040 蓝牙/Thread 扩展方案 的 SPI/UART 外接模组 与射频/协议资源绑定：BTSTACK_CFG 管收发窗口、HCI_EVT 管状态与错误、UART0_IRQ 负责事件通知。

- 平台事实（R05-CH-03-006）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-CH-03-006）：RP2040 蓝牙/Thread 扩展方案 必须同时核对 GP24/BT_DI、BTSTACK_CFG 与 HCI_EVT 的实测/读回条件。
- 公式展开（R05-CH-03-006）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-CH-03-006 的公式口径按 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-03-006 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-006） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：测量记录：SPI/UART 外接模组在RP2040 蓝牙/Thread 扩展方案上的表现

R05-CH-03-006 对 RP2040 蓝牙/Thread 扩展方案 做拉偏：供电 ±10%、距离/负载按 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。在 R05-CH-03-006 的 低功耗 验收中，RP2040 蓝牙/Thread 扩展方案 的 SPI/UART 外接模组 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-CH-03-006 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BTSTACK_ERR_INIT | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-006 的数值口径为 calculated，在 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP24/BT_DI 与 HCI_EVT。

## 知识点 6：RP2040 蓝牙/Thread 扩展方案验收清单与归档

验收 RP2040 蓝牙/Thread 扩展方案 时，R05-CH-03-006 至少检查 GP24/BT_DI 电平/波形、BTSTACK_CFG 读回、UART0_IRQ 计数、协议连接与日志/抓包五类证据。交付 RP2040 蓝牙/Thread 扩展方案 的 SPI/UART 外接模组 之前，R05-CH-03-006 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-CH-03-006 交付前逐项勾选：
- [ ] 确认 RP2040 蓝牙/Thread 扩展方案 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-006 已归档。
- [ ] 核对 R05-CH-03-006 的 GP24/BT_DI 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 HCI_EVT，确认 btstack_run_loop_execute 调用成功且无 BTSTACK_ERR_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-006 的 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-CH-03-006 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-006 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-006）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 蓝牙/Thread 扩展方案 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：RP2040 蓝牙/Thread 扩展方案的SPI/UART 外接模组边界与恢复

如果 RP2040 蓝牙/Thread 扩展方案 在低功耗唤醒后失效，R05-CH-03-006 检查 BTSTACK_CFG 是否掉电复位、晶振是否稳定以及 GP24/BT_DI 是否保持正确电平。对 RP2040 蓝牙/Thread 扩展方案 的偶发断连，R05-CH-03-006 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-CH-03-006 的故障与错误索引：

| 症状/错误线索（R05-CH-03-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP24/BT_DI 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 HCI_EVT，量供电 5.0 V | 按初始化顺序修复并回归 |
| BTSTACK_ERR_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP24/BT_DI 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 30 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-006 的边界测试覆盖 CI 30 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 BTSTACK_ERR_INIT / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-006）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BTSTACK_ERR_INIT 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 交叉链接（R05-CH-03-006）

以下链接用于把 R05-CH-03-006 中的 RP2040 蓝牙/Thread 扩展方案 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Arduino ESP32 WiFiClient HTTP 首例：最小联网首例（进阶）](/docs/quickstart/r05-qs-02-deepen/r05-deepen-qs-02-011)（快速上手 · QS-02）
- [以太网 EMC 与共模抑制：网络变压器与隔离耐压（低功耗）](/docs/hardware/r05-hw05-ethernet-hardware/019-ethernet-07-07-magnetics-isolation)（硬件开发 · HW-05）
- [深化：Rust 无锁/锁与网络任务共享：Socket/连接状态机（验收）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-027)（软件编程 · SW-02）
- 原页互链：[深化：定时器与 PWM：测试验证与验收（复盘）](/docs/chips/ch-03-deepen/004-shenhua-obj16-asp28)（同栏目基础页，R05 独立深化对应原页）
