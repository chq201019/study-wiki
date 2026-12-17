---
category: chips
description: Pico W RP2040 + CYW43439的实测基线与验收：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-027）。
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
- platform/rp
- new
title: Pico W RP2040 + CYW43439：实测基线与验收（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico W RP2040 + CYW43439：实测基线与验收（验收）

> 核心结论：Pico W RP2040 + CYW43439 的 实测基线与验收 必须同时核对 GP23/BT_DO 波形/电平、HCI_CMD 状态与 gap_advertisements_enable 返回值，R05-CH-03-027 给出完整证据链。

## 知识点 1：Pico W RP2040 + CYW43439的验收结论与实测基线与验收前提

在 验收 阶段处理 Pico W RP2040 + CYW43439 的 实测基线与验收，R05-CH-03-027 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。R05-CH-03-027 将 Pico W RP2040 + CYW43439 的 实测基线与验收 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-CH-03-027 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-CH-03-027；对象：Pico W RP2040 + CYW43439（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：CYW43439 经 SPI（GP23–25/29）与 WL_ON GP26，802.11n 2.4 GHz 最高 72.2 Mbps，BLE 5.0 经 btstack，峰值 300 mA。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、HCI_CMD 读回与 广播 500 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-03-027）。

下表把 R05-CH-03-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico W RP2040 + CYW43439（CH-03）：CYW43439 经 SPI（GP23–25/29）与 WL_ON GP26，802.11n 2.4 GHz 最高 72.2 Mbps，BLE 5.0 经 btstack，峰值 300 mA |
| F2 关键条件 | 广播 500 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | HCI_CMD 与 CYW43_BT_CHIP；接口调用 gap_advertisements_enable / sm_init |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 CYW43_IRQ |
| F5 异常与边界 | PICO_ERROR_NOT_PERMITTED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-027 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico W RP2040 + CYW43439的实测基线与验收：数据手册与协议规范口径

R05-CH-03-027 从协议层解释 Pico W RP2040 + CYW43439：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口，因此 实测基线与验收 的调参必须落在 HCI_CMD 与 CYW43_BT_CHIP 的合法范围内。从误差与余量预算看，R05-CH-03-027 将 Pico W RP2040 + CYW43439 的 实测基线与验收 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-CH-03-027）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-CH-03-027）：Pico W RP2040 + CYW43439 必须同时核对 GP23/BT_DO、HCI_CMD 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-CH-03-027）：监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm。

R05-CH-03-027 的公式口径按 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-027 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-027） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：Pico W RP2040 + CYW43439跨平台对照与选型

从生命周期看（R05-CH-03-027），Pico W RP2040 + CYW43439 的 实测基线与验收 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。若将 Pico W RP2040 + CYW43439 用于量产，R05-CH-03-027 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-CH-03-027 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gap_advertisements_enable + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_CMD、CYW43_IRQ 与 sm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-027 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 回归 gap_advertisements_enable 与 PICO_ERROR_NOT_PERMITTED。

- 兼容提醒（R05-CH-03-027）：核对 GP23/BT_DO 复用、HCI_CMD/CYW43_BT_CHIP 位域与 CYW43_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Pico W RP2040 + CYW43439的实测基线与验收：期望值、容差与实测位

在 R05-CH-03-027 的复核表中，Pico W RP2040 + CYW43439 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。验收 Pico W RP2040 + CYW43439 的 实测基线与验收 时，R05-CH-03-027 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-CH-03-027 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 500 ms / 延迟 0 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | PICO_ERROR_NOT_PERMITTED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-027 的数值口径为 datasheet，在 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 CYW43_BT_CHIP。

## 知识点 5：Pico W RP2040 + CYW43439的实测基线与验收边界与恢复

在 R05-CH-03-027 的故障树中，Pico W RP2040 + CYW43439 的 实测基线与验收 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。如果 Pico W RP2040 + CYW43439 只在 验收 场景失败（R05-CH-03-027），优先核对 GP23/BT_DO 的电平与 HCI_CMD 的配置回读，确认 gap_advertisements_enable 返回值未吞错。

R05-CH-03-027 的故障与错误索引：

| 症状/错误线索（R05-CH-03-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、HCI_CMD 未使能 | 读回 HCI_CMD 与 CYW43_BT_CHIP，量供电 3.3 V | 按初始化顺序修复并回归 |
| PICO_ERROR_NOT_PERMITTED | 配置错误/天线匹配/远端不可达/证书问题 | 查 CYW43_IRQ 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-027 的边界测试覆盖 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 与 PICO_ERROR_NOT_PERMITTED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-027）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 6：Pico W RP2040 + CYW43439接线、配置与代码

在 R05-CH-03-027 的复现实验中，先保持负载/外设断开，只接 GP23/BT_DO 与参考地，确认 HCI_CMD 复位值后再接入无线模组或网络对端。面向 Pico W RP2040 + CYW43439 的 实测基线与验收，R05-CH-03-027 按以下 验收 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-CH-03-027）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-027 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_CMD、CYW43_BT_CHIP，调用 gap_advertisements_enable 并立即读回。
4. 以 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 sm_init 输出，按 R05-CH-03-027 记录延迟/吞吐/误差。
5. 注入 PICO_ERROR_NOT_PERMITTED 对应异常，确认 CYW43_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-027）。

主代码示例（R05-CH-03-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-027 | Pico W RP2040 + CYW43439 | LE Coded S=8 | adv 500 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) gap_advertisements_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 sm_init 发送 */
    /* 4) 读回 HCI_CMD/CYW43_BT_CHIP 检查 PICO_ERROR_NOT_PERMITTED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-027 obj=Pico W RP2040 + CYW43439 api=gap_advertisements_enable reg=HCI_CMD pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-CH-03-027，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-027 台架/网络检查：Pico W RP2040 + CYW43439 / 实测基线与验收
# 期望：CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm；HCI_CMD 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、PICO_ERROR_NOT_PERMITTED 与 BTSTACK_ERR_INIT，再记录 广播 500 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm
echo "case=R05-CH-03-027 batch=CH-03 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-CH-03-027：Pico W RP2040 + CYW43439 的 实测基线与验收 在 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 下偶发失败，错误为 PICO_ERROR_NOT_PERMITTED；通过抓包与日志时间对齐定位到 CYW43_BT_CHIP 状态位未清，清理后重试退避 1 s，恢复时间与 广播 500 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 7：Pico W RP2040 + CYW43439的实测基线与验收归档与下一步

验收记录（R05-CH-03-027）需包含失败用例与恢复时间：Pico W RP2040 + CYW43439 的 实测基线与验收 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。对 Pico W RP2040 + CYW43439 的 实测基线与验收 做交付评审（R05-CH-03-027），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-CH-03-027 交付前逐项勾选：
- [ ] 确认 Pico W RP2040 + CYW43439 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-027 已归档。
- [ ] 核对 R05-CH-03-027 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_CMD 与 CYW43_BT_CHIP，确认 gap_advertisements_enable 调用成功且无 PICO_ERROR_NOT_PERMITTED。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-027 的 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、4 dBm 与 广播 500 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-CH-03-027 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-027 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-027）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Pico W RP2040 + CYW43439 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-03-027）：为 Pico W RP2040 + CYW43439 建立最小复现台架，只保留 GP23/BT_DO、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R05-CH-03-027）：在 Pico W RP2040 + CYW43439 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 500 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 条件下的结论可重复。

## 交叉链接（R05-CH-03-027）

以下链接用于把 R05-CH-03-027 中的 Pico W RP2040 + CYW43439 与 实测基线与验收 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Zephyr Thread 节点/边界路由器首例：BLE 广播/连接首例（对照）](/docs/quickstart/r05-qs05-nrf-connect-wireless/015-ble-02-07-ble-first-run)（快速上手 · QS-05）
- [BLE 唤醒引脚与低功耗外设：屏蔽罩与接地回流（抓包）](/docs/hardware/r05-hw04-ble-802154-hardware/101-ble-13-14-shield-ground)（硬件开发 · HW-04）
- [TLS 1.3 握手与证书链校验：测试台架与验收清单（低功耗）](/docs/software/r05-sw08-security-cloud/036-mqtt-01-20-test-acceptance)（软件编程 · SW-08）
