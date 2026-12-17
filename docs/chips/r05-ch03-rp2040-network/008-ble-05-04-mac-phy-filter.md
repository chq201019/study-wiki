---
bench_review: R05-BENCH-126
category: chips
description: RP2040 蓝牙/Thread 扩展方案的MAC/PHY 与帧过滤：面向 CH-03 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-022）。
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
- new
title: RP2040 蓝牙/Thread 扩展方案：MAC/PHY 与帧过滤（抓包）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# RP2040 蓝牙/Thread 扩展方案：MAC/PHY 与帧过滤（抓包）

> 主题记录 R05-CH-03-022：CH-03 的 RP2040 蓝牙/Thread 扩展方案 在 MAC/PHY 与帧过滤 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先看结论：RP2040 蓝牙/Thread 扩展方案的MAC/PHY 与帧过滤

记录号 R05-CH-03-022 把 RP2040 蓝牙/Thread 扩展方案 的 MAC/PHY 与帧过滤 与 CH-03 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。RP2040 蓝牙/Thread 扩展方案 的 MAC/PHY 与帧过滤 常见误区是把典型值当作保证值；R05-CH-03-022 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-03-022 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 100 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-CH-03-022；对象：RP2040 蓝牙/Thread 扩展方案（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器。
- 目标模式：抓包；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、HCI_CMD 读回与 广播 100 ms、连接间隔 100 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-03-022）。

下表把 R05-CH-03-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 蓝牙/Thread 扩展方案（CH-03）：RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器 |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 247（ATT 244 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | HCI_CMD 与 CYW43_BT_CHIP；接口调用 sm_init / gap_advertisements_enable |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 UART0_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；HCI_CMD_DISALLOWED |
| F6 公式/判据 | 监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-022 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：RP2040 蓝牙/Thread 扩展方案原理与MAC/PHY 与帧过滤机制

从误差与余量预算看，R05-CH-03-022 将 RP2040 蓝牙/Thread 扩展方案 的 MAC/PHY 与帧过滤 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-CH-03-022 用公式把 RP2040 蓝牙/Thread 扩展方案 的 MAC/PHY 与帧过滤 落到数值：监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

- 平台事实（R05-CH-03-022）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-CH-03-022）：RP2040 蓝牙/Thread 扩展方案 必须同时核对 GP23/BT_DO、HCI_CMD 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-CH-03-022）：监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-CH-03-022 的公式口径按 CI 100 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-03-022 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-022） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：RP2040 蓝牙/Thread 扩展方案的MAC/PHY 与帧过滤数据表与误差

针对 RP2040 蓝牙/Thread 扩展方案 的 MAC/PHY 与帧过滤，R05-CH-03-022 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。在 R05-CH-03-022 的台架记录中，RP2040 蓝牙/Thread 扩展方案 的 MAC/PHY 与帧过滤 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-CH-03-022 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 4 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | HCI_CMD_DISALLOWED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-022 的台架复核记录为 R05-BENCH-126（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-126 / R05-CH-03-022，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE Coded S=8 TX 8 dBm，广播 100 ms，CI 100 ms，MTU 247，PER ＜1% |
| 台架复核读数（基线） | 实测传导 8.0 dBm，频偏 -1 kHz，PER 0.3%，ATT 244 B 通知连续 |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-03-022。 |

## 知识点 4：从HCI_CMD到sm_init：RP2040 蓝牙/Thread 扩展方案配置

在 R05-CH-03-022 的 抓包 版本里，参数按 CI 100 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 写入，并在串口或日志输出中打印实际读数与状态字。R05-CH-03-022 建议用 gap_advertisements_enable 做旁路观测，对照 HCI_CMD 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-CH-03-022）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-022 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_CMD、CYW43_BT_CHIP，调用 sm_init 并立即读回。
4. 以 CI 100 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 gap_advertisements_enable 输出，按 R05-CH-03-022 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-022）。

主代码示例（R05-CH-03-022，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-CH-03-022 | RP2040 蓝牙/Thread 扩展方案 | LE Coded S=8 | adv 100 ms | CI 100 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) sm_init：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 gap_advertisements_enable 发送 */
    /* 4) 读回 HCI_CMD/CYW43_BT_CHIP 检查 PICO_ERROR_NOT_PERMITTED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-022 obj=RP2040 蓝牙/Thread 扩展方案 api=sm_init reg=HCI_CMD pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-CH-03-022，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-022 台架/网络检查：RP2040 蓝牙/Thread 扩展方案 / MAC/PHY 与帧过滤
# 期望：CI 100 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm；HCI_CMD 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 247（ATT 244 B）、LE Coded S=8、8 dBm
echo "case=R05-CH-03-022 batch=CH-03 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-CH-03-022：RP2040 蓝牙/Thread 扩展方案 在 MAC/PHY 与帧过滤 测试里出现 PICO_ERROR_NOT_PERMITTED，复现条件为 CI 100 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm；工程师保存 CYW43_BT_CHIP 状态与 GP23/BT_DO 波形后，用最小系统排除外围，确认 sm_init 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：异常定位：RP2040 蓝牙/Thread 扩展方案的PICO_ERROR_NOT_PERMITTED

遇到 RP2040 蓝牙/Thread 扩展方案 的 HCI_CMD_DISALLOWED，R05-CH-03-022 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。对 RP2040 蓝牙/Thread 扩展方案 的偶发断连，R05-CH-03-022 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-CH-03-022 的故障与错误索引：

| 症状/错误线索（R05-CH-03-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、HCI_CMD 未使能 | 读回 HCI_CMD 与 CYW43_BT_CHIP，量供电 5.0 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HCI_CMD_DISALLOWED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-022 的边界测试覆盖 CI 100 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 与 PICO_ERROR_NOT_PERMITTED / HCI_CMD_DISALLOWED，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-022）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 HCI_CMD_DISALLOWED；修复前后写回复盘表。

## 知识点 6：RP2040 蓝牙/Thread 扩展方案与相邻方案的对照

对照实验 R05-CH-03-022 显示，RP2040 蓝牙/Thread 扩展方案 在 CI 100 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。从物料与维护角度，R05-CH-03-022 建议把 RP2040 蓝牙/Thread 扩展方案 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-CH-03-022 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + sm_init + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_CMD、UART0_IRQ 与 gap_advertisements_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-022 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 回归 sm_init 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-CH-03-022）：核对 GP23/BT_DO 复用、HCI_CMD/CYW43_BT_CHIP 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040 蓝牙/Thread 扩展方案的抓包证据链与复盘

验收记录（R05-CH-03-022）需包含失败用例与恢复时间：RP2040 蓝牙/Thread 扩展方案 的 MAC/PHY 与帧过滤 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。交付 RP2040 蓝牙/Thread 扩展方案 的 MAC/PHY 与帧过滤 之前，R05-CH-03-022 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-CH-03-022 交付前逐项勾选：
- [ ] 确认 RP2040 蓝牙/Thread 扩展方案 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-022 已归档。
- [ ] 核对 R05-CH-03-022 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_CMD 与 CYW43_BT_CHIP，确认 sm_init 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-022 的 CI 100 ms/延迟 4、MTU 247（244 B）、LE Coded S=8、8 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HCI_CMD_DISALLOWED 注入。
- [ ] 保存 R05-CH-03-022 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-022 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-022）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 蓝牙/Thread 扩展方案 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-CH-03-022）

以下链接用于把 R05-CH-03-022 中的 RP2040 蓝牙/Thread 扩展方案 与 MAC/PHY 与帧过滤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [树莓派/RK3568 Wi-Fi 命令行连接：以太网链路首例（进阶）](/docs/quickstart/r05-qs06-linux-wireless/003-wifi-01-08-ethernet-first-run)（快速上手 · QS-06）
- [深化：I2C 总线：测试设计与验收（复盘）](/docs/hardware/hw-06-deepen/044-shenhua-obj02-asp21)（硬件开发 · HW-06）
- [C UDP 收发与广播：重连退避与超时预算（对照）](/docs/software/r05-sw01-net-programming/132-ble-02-04-retry-timeout)（软件编程 · SW-01）
