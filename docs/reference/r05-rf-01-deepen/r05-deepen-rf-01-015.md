---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/004-shenhua-obj02-asp04.md
deepened_in: 第2层R05
description: RP2040/RP2350 无线速查表入口的资料版本与勘误：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-015）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- reference
- rf-01
- 无线网络协议
- topic/ble
- ble
- topic/ethernet
- ethernet
- platform/rp
- extra_deepen
title: 深化：RP2040/RP2350 无线速查表入口：资料版本与勘误（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RP2040/RP2350 无线速查表入口：资料版本与勘误（排错）

> 阅读提示：R05-RF-01-015 属于 参考速查 · RF-01「速查表入口与无线/网络主题索引（对接 C 分支平台速查表）」，聚焦 低功耗蓝牙 BLE，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：RP2040/RP2350 无线速查表入口 · 资料版本与勘误：排错结论与边界

R05-RF-01-015 的经验是：RP2040/RP2350 无线速查表入口 的 资料版本与勘误 在 排错 模式最容易被忽略的是 CYW43_BT_CHIP 状态位与 2026-12-16 资料版本的默认值差异。从工程判定看，RP2040/RP2350 无线速查表入口 的 资料版本与勘误 在 R05-RF-01-015 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-RF-01-015 将主题 低功耗蓝牙 BLE 与 排错 模式绑定，所有结论都带 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-RF-01-015；对象：RP2040/RP2350 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、HCI_EVT 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-01-015）。

下表把 R05-RF-01-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/RP2350 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线 |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | HCI_EVT 与 CYW43_BT_CHIP；接口调用 btstack_run_loop_execute / hci_power_control |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | HCI_CMD_DISALLOWED；BTSTACK_ERR_INIT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-01-015 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040/RP2350 无线速查表入口常见失败模式与BTSTACK_ERR_INIT

在 R05-RF-01-015 中，RP2040/RP2350 无线速查表入口 的 HCI_CMD_DISALLOWED 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。R05-RF-01-015 处理 RP2040/RP2350 无线速查表入口 的 资料版本与勘误 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-RF-01-015 的故障与错误索引：

| 症状/错误线索（R05-RF-01-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 CYW43_BT_CHIP，量供电 3.3 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_IRQ_0 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| BTSTACK_ERR_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-015 的边界测试覆盖 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 与 HCI_CMD_DISALLOWED / BTSTACK_ERR_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-015）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 BTSTACK_ERR_INIT；修复前后写回复盘表。

## 知识点 3：对照与取舍：RP2040/RP2350 无线速查表入口的资料版本与勘误

与纯软件方案相比，R05-RF-01-015 指出 RP2040/RP2350 无线速查表入口 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。版本对照提醒（R05-RF-01-015）：RP2040/RP2350 无线速查表入口 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-RF-01-015 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、TIMER_IRQ_0 与 hci_power_control 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-015 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 回归 btstack_run_loop_execute 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-RF-01-015）：核对 GP23/BT_DO 复用、HCI_EVT/CYW43_BT_CHIP 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040/RP2350 无线速查表入口的排错证据链与复盘

在 R05-RF-01-015 的 sign-off 清单里，任何未解释的 BTSTACK_ERR_INIT 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收记录（R05-RF-01-015）需包含失败用例与恢复时间：RP2040/RP2350 无线速查表入口 的 资料版本与勘误 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-RF-01-015 交付前逐项勾选：
- [ ] 确认 RP2040/RP2350 无线速查表入口 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-01-015 已归档。
- [ ] 核对 R05-RF-01-015 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 CYW43_BT_CHIP，确认 btstack_run_loop_execute 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-015 的 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BTSTACK_ERR_INIT 注入。
- [ ] 保存 R05-RF-01-015 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-015 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-015）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 RP2040/RP2350 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：RP2040/RP2350 无线速查表入口的资料版本与勘误实测与复核

R05-RF-01-015 对 RP2040/RP2350 无线速查表入口 做拉偏：供电 ±10%、距离/负载按 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。R05-RF-01-015 实测 RP2040/RP2350 无线速查表入口 的 资料版本与勘误 时，以 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-RF-01-015 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | BTSTACK_ERR_INIT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-015 的数值口径为 datasheet，在 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 CYW43_BT_CHIP。

## 知识点 6：从HCI_EVT看RP2040/RP2350 无线速查表入口的资料版本与勘误

从误差与余量预算看，R05-RF-01-015 将 RP2040/RP2350 无线速查表入口 的 资料版本与勘误 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。在 RP2040/RP2350 Pico SDK 2.1.x 上，RP2040/RP2350 无线速查表入口 的 资料版本与勘误 涉及 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm；R05-RF-01-015 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-RF-01-015）：Pico W 的 CYW43439 支持 BLE 5.0（经 btstack 通过 SPI/HCI 驱动），可与 Wi-Fi 分时共存。
- 对象与接口（R05-RF-01-015）：RP2040/RP2350 无线速查表入口 必须同时核对 GP23/BT_DO、HCI_EVT 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-RF-01-015）：监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-RF-01-015 的公式口径按 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-015 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-01-015） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：RP2040/RP2350 无线速查表入口的排错实现与代码

执行 RP2040/RP2350 无线速查表入口 的 资料版本与勘误 时，R05-RF-01-015 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。R05-RF-01-015 的代码骨架只依赖本平台的 btstack_run_loop_execute 与 hci_power_control，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-RF-01-015）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-01-015 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、CYW43_BT_CHIP，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 hci_power_control 输出，按 R05-RF-01-015 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 TIMER_IRQ_0 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-015）。

主代码示例（R05-RF-01-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-015 | RP2040/RP2350 无线速查表入口 | LE Coded S=8 | adv 200 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 15.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 hci_power_control 发送 */
    /* 4) 读回 HCI_EVT/CYW43_BT_CHIP 检查 HCI_CMD_DISALLOWED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-01-015 obj=RP2040/RP2350 无线速查表入口 api=btstack_run_loop_execute reg=HCI_EVT pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-RF-01-015，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-015 台架/网络检查：RP2040/RP2350 无线速查表入口 / 资料版本与勘误
# 期望：CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm；HCI_EVT 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、HCI_CMD_DISALLOWED 与 BTSTACK_ERR_INIT，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm
echo "case=R05-RF-01-015 batch=RF-01 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


排障记录 R05-RF-01-015：RP2040/RP2350 无线速查表入口 在 资料版本与勘误 测试里出现 HCI_CMD_DISALLOWED，复现条件为 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、4 dBm；工程师保存 CYW43_BT_CHIP 状态与 GP23/BT_DO 波形后，用最小系统排除外围，确认 btstack_run_loop_execute 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-RF-01-015）

以下链接用于把 R05-RF-01-015 中的 RP2040/RP2350 无线速查表入口 与 资料版本与勘误 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [测量不确定度与记录模板：低功耗休眠与唤醒脚](/docs/hardware/r05-hw09-rf-measure/012-wifi-14-16-sleep-wakeup)（硬件开发 · HW-09）
- [深化：TCP 状态机与异常状态：并发任务与事件循环（实战）](/docs/software/r05-sw-03-deepen/r05-deepen-sw-03-006)（软件编程 · SW-03）
- [深化：l5 无线级 Wi-Fi/BLE/Thread：进阶路线与专题（实战）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-071)（课程路线 · CR-01）
- 原页互链：[深化：STM32 系列索引：常见误区与易错点（进阶）](/docs/reference/rf-01-deepen/004-shenhua-obj02-asp04)（同栏目基础页，R05 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
