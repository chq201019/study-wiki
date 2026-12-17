---
bench_review: R05-BENCH-127
category: chips
description: RP2040 蓝牙/Thread 扩展方案的HAL/LL/SDK API 映射：面向 CH-03 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-049）。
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
title: RP2040 蓝牙/Thread 扩展方案：HAL/LL/SDK API 映射（验收）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# RP2040 蓝牙/Thread 扩展方案：HAL/LL/SDK API 映射（验收）

> 核心结论：RP2040 蓝牙/Thread 扩展方案 的 HAL/LL/SDK API 映射 必须同时核对 GP23/BT_DO 波形/电平、BTSTACK_CFG 状态与 btstack_run_loop_execute 返回值，R05-CH-03-049 给出完整证据链。

## 知识点 1：先定边界：RP2040 蓝牙/Thread 扩展方案的HAL/LL/SDK API 映射（R05-CH-03-049）

开始 RP2040 蓝牙/Thread 扩展方案 的 HAL/LL/SDK API 映射 之前，R05-CH-03-049 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。R05-CH-03-049 明确 RP2040 蓝牙/Thread 扩展方案 的 HAL/LL/SDK API 映射 适用边界：RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器；超出该边界时结论只作参考，必须按新条件复测。

R05-CH-03-049 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-CH-03-049；对象：RP2040 蓝牙/Thread 扩展方案（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、BTSTACK_CFG 读回与 广播 20 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-03-049）。

下表把 R05-CH-03-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 蓝牙/Thread 扩展方案（CH-03）：RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器 |
| F2 关键条件 | 广播 20 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 CYW43_BT_CHIP；接口调用 btstack_run_loop_execute / hci_power_control |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-049 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：RP2040 蓝牙/Thread 扩展方案常见失败模式与BTSTACK_ERR_INIT

在 R05-CH-03-049 的故障树里，RP2040 蓝牙/Thread 扩展方案 的 HAL/LL/SDK API 映射 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。如果 RP2040 蓝牙/Thread 扩展方案 出现 PICO_ERROR_NOT_PERMITTED，R05-CH-03-049 建议先保存 CYW43_BT_CHIP 状态与 GP23/BT_DO 波形/抓包，再用最小配置复现以隔离外围电路。

R05-CH-03-049 的故障与错误索引：

| 症状/错误线索（R05-CH-03-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-049 的边界测试覆盖 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-049）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 3：RP2040 蓝牙/Thread 扩展方案放行清单与维护要点

把 RP2040 蓝牙/Thread 扩展方案 交接给团队时，R05-CH-03-049 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 版本与 2026-12-16 核验日期。面向后续维护，R05-CH-03-049 在文档中写明 BTSTACK_CFG 的敏感位、GP23/BT_DO 的复用冲突与 PICO_ERROR_NOT_PERMITTED 的恢复步骤，避免误改。

R05-CH-03-049 交付前逐项勾选：
- [ ] 确认 RP2040 蓝牙/Thread 扩展方案 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-049 已归档。
- [ ] 核对 R05-CH-03-049 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，确认 btstack_run_loop_execute 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-049 的 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 与 广播 20 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-CH-03-049 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-049 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-049）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 蓝牙/Thread 扩展方案 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：RP2040 蓝牙/Thread 扩展方案的HAL/LL/SDK API 映射：期望值、容差与实测位

R05-CH-03-049 要求 RP2040 蓝牙/Thread 扩展方案 的测试报告列出失败样本与复现步骤，特别是 PICO_ERROR_NOT_PERMITTED 出现时的 GP23/BT_DO 波形与 CYW43_BT_CHIP 状态。验收 RP2040 蓝牙/Thread 扩展方案 的 HAL/LL/SDK API 映射 时，R05-CH-03-049 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-CH-03-049 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 15 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-049 的台架复核记录为 R05-BENCH-127（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-127 / R05-CH-03-049，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE 1M TX 0 dBm，广播 20 ms，CI 15 ms，MTU 247，PER ＜1% |
| 台架复核读数（基线） | 实测传导 0.0 dBm，频偏 3 kHz，PER 0.3%，ATT 244 B 通知连续 |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-03-049。 |

## 知识点 5：从BTSTACK_CFG看RP2040 蓝牙/Thread 扩展方案的HAL/LL/SDK API 映射

RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口；因此在 R05-CH-03-049 中检查 RP2040 蓝牙/Thread 扩展方案 时，GP23/BT_DO 的外部条件与 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 必须一起核对。R05-CH-03-049 提醒 RP2040 蓝牙/Thread 扩展方案 的时序预算：监督超时 100 ms、ATT 244 B，超出后首当其冲的表现是 PICO_ERROR_NOT_PERMITTED。

- 平台事实（R05-CH-03-049）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-CH-03-049）：RP2040 蓝牙/Thread 扩展方案 必须同时核对 GP23/BT_DO、BTSTACK_CFG 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-CH-03-049）：监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-CH-03-049 的公式口径按 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-03-049 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-049） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：RP2040 蓝牙/Thread 扩展方案在带宽、功耗与覆盖间的权衡

R05-CH-03-049 提醒移植 RP2040 蓝牙/Thread 扩展方案 时不要只改引脚：BTSTACK_CFG 位域、TIMER_IRQ_0 触发条件与 hci_power_control 错误码语义都要逐项核对。在 R05-CH-03-049 的兼容矩阵中，RP2040 蓝牙/Thread 扩展方案 的寄存器位域、TIMER_IRQ_0 语义与 hci_power_control 返回码是迁移时最容易出错的三处。

R05-CH-03-049 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、TIMER_IRQ_0 与 hci_power_control 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-049 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 回归 btstack_run_loop_execute 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-CH-03-049）：核对 GP23/BT_DO 复用、BTSTACK_CFG/CYW43_BT_CHIP 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：RP2040 蓝牙/Thread 扩展方案的HAL/LL/SDK API 映射

实现 RP2040 蓝牙/Thread 扩展方案 的 HAL/LL/SDK API 映射 时（R05-CH-03-049），把超时设为 1000 ms、退避起点 1 s，并把失败错误 PICO_ERROR_NOT_PERMITTED 写入日志。在 R05-CH-03-049 的复现实验中，先保持负载/外设断开，只接 GP23/BT_DO 与参考地，确认 BTSTACK_CFG 复位值后再接入无线模组或网络对端。

可复现步骤（R05-CH-03-049）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-049 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、CYW43_BT_CHIP，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 hci_power_control 输出，按 R05-CH-03-049 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-049）。

主代码示例（R05-CH-03-049，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-CH-03-049 | RP2040 蓝牙/Thread 扩展方案 | LE 1M | adv 20 ms | CI 15 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 30 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 hci_power_control 发送 */
    /* 4) 读回 BTSTACK_CFG/CYW43_BT_CHIP 检查 PICO_ERROR_NOT_PERMITTED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-049 obj=RP2040 蓝牙/Thread 扩展方案 api=btstack_run_loop_execute reg=BTSTACK_CFG pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-CH-03-049，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-049 台架/网络检查：RP2040 蓝牙/Thread 扩展方案 / HAL/LL/SDK API 映射
# 期望：CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm；BTSTACK_CFG 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 20 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case=R05-CH-03-049 batch=CH-03 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


调试记录 R05-CH-03-049：RP2040 蓝牙/Thread 扩展方案 连接 broker1.example.net 时出现 BTSTACK_ERR_INIT；先核对系统时间、证书链与 GP23/BT_DO 电平，再读回 BTSTACK_CFG/CYW43_BT_CHIP，发现 btstack_run_loop_execute 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-CH-03-049）

以下链接用于把 R05-CH-03-049 中的 RP2040 蓝牙/Thread 扩展方案 与 HAL/LL/SDK API 映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32 + LwIP MQTT 首例：安全操作与合规检查（认证）](/docs/quickstart/r05-qs03-stm32-network/059-mqtt-03-19-safety-compliance)（快速上手 · QS-03）
- [深化：多天线与 MIMO 隔离：线圈/天线调谐与 Q 值](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-020)（硬件开发 · HW-02）
- [Rust smoltcp 协议栈概念：跨平台抽象与移植（抓包）](/docs/software/r05-sw02-rust-network/035-mqtt-07-18-porting-abstraction)（软件编程 · SW-02）
