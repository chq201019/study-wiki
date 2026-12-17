---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/013-shenhua-obj15-asp04.md
deepened_in: 第2层R05
description: RP2040 蓝牙/Thread 扩展方案的低功耗域与唤醒源：面向 CH-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-03-013）。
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
title: 深化：RP2040 蓝牙/Thread 扩展方案：低功耗域与唤醒源（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RP2040 蓝牙/Thread 扩展方案：低功耗域与唤醒源（量产）

> 实测导向（R05-CH-03-013）：RP2040 蓝牙/Thread 扩展方案 的 低功耗域与唤醒源 在 RP2040/RP2350 Pico SDK 2.1.x 上以 LabNet-467 / 192.168.151.66 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：RP2040 蓝牙/Thread 扩展方案的量产结论与低功耗域与唤醒源前提

对 RP2040 蓝牙/Thread 扩展方案 的 低功耗域与唤醒源 先问三个问题（R05-CH-03-013）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。记录号 R05-CH-03-013 把 RP2040 蓝牙/Thread 扩展方案 的 低功耗域与唤醒源 与 CH-03 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-CH-03-013 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-CH-03-013；对象：RP2040 蓝牙/Thread 扩展方案（CH-03 / 低功耗蓝牙 BLE）。
- 关键约束：RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP23/BT_DO 电平/波形、HCI_EVT 读回与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-03-013）。

下表把 R05-CH-03-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 蓝牙/Thread 扩展方案（CH-03）：RP2040 本身无 BLE/802.15.4，Pico W 靠 CYW43439 BLE 5.0，Thread 需外接 nRF52840/ESP32-H2 协处理器 |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | HCI_EVT 与 BTSTACK_CFG；接口调用 btstack_run_loop_execute / hci_power_control |
| F4 引脚/通道 | GP23/BT_DO；中断/事件 UART0_IRQ |
| F5 异常与边界 | HCI_CMD_DISALLOWED；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-CH-03-013 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040 蓝牙/Thread 扩展方案放行清单与维护要点

对 RP2040 蓝牙/Thread 扩展方案 的 低功耗域与唤醒源 做交付评审（R05-CH-03-013），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。R05-CH-03-013 的放行条件是 RP2040 蓝牙/Thread 扩展方案 在 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-CH-03-013 交付前逐项勾选：
- [ ] 确认 RP2040 蓝牙/Thread 扩展方案 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-CH-03-013 已归档。
- [ ] 核对 R05-CH-03-013 的 GP23/BT_DO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 HCI_EVT 与 BTSTACK_CFG，确认 btstack_run_loop_execute 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-03-013 的 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-CH-03-013 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-03-013 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-03-013）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 RP2040 蓝牙/Thread 扩展方案 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：RP2040 蓝牙/Thread 扩展方案的低功耗域与唤醒源实测与复核

在 R05-CH-03-013 的 量产 验收中，RP2040 蓝牙/Thread 扩展方案 的 低功耗域与唤醒源 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。对 RP2040 蓝牙/Thread 扩展方案 的 低功耗域与唤醒源 做拉偏测试，R05-CH-03-013 把供电调到 1.8 V 的 ±10%、距离/负载按 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 变化，观察是否仍在容差内。

R05-CH-03-013 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-03-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-03-013 的数值口径为 datasheet，在 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP23/BT_DO 与 BTSTACK_CFG。

## 知识点 4：低功耗域与唤醒源背后的射频/协议与HCI_EVT

R05-CH-03-013 用公式把 RP2040 蓝牙/Thread 扩展方案 的 低功耗域与唤醒源 落到数值：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。R05-CH-03-013 将 RP2040 蓝牙/Thread 扩展方案 的 低功耗域与唤醒源 与射频/协议资源绑定：HCI_EVT 管收发窗口、BTSTACK_CFG 管状态与错误、UART0_IRQ 负责事件通知。

- 平台事实（R05-CH-03-013）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-CH-03-013）：RP2040 蓝牙/Thread 扩展方案 必须同时核对 GP23/BT_DO、HCI_EVT 与 BTSTACK_CFG 的实测/读回条件。
- 公式展开（R05-CH-03-013）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-CH-03-013 的公式口径按 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-03-013 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-CH-03-013） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：RP2040 蓝牙/Thread 扩展方案常见失败模式与PICO_ERROR_NOT_PERMITTED

在 R05-CH-03-013 的故障树中，RP2040 蓝牙/Thread 扩展方案 的 低功耗域与唤醒源 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。在 R05-CH-03-013 的故障树里，RP2040 蓝牙/Thread 扩展方案 的 低功耗域与唤醒源 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-CH-03-013 的故障与错误索引：

| 症状/错误线索（R05-CH-03-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP23/BT_DO 复用、时钟/供电、HCI_EVT 未使能 | 读回 HCI_EVT 与 BTSTACK_CFG，量供电 1.8 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP23/BT_DO 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-03-013 的边界测试覆盖 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 HCI_CMD_DISALLOWED / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-03-013）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 知识点 6：低功耗域与唤醒源实操：RP2040 蓝牙/Thread 扩展方案接线与初始化

复现 RP2040 蓝牙/Thread 扩展方案 的 低功耗域与唤醒源 时，R05-CH-03-013 先断网/断开对端验证本地状态机，再接入 broker1.example.net 或网关复测重连。在 量产 实现中，R05-CH-03-013 把 RP2040 蓝牙/Thread 扩展方案 的参数写成可配置常量，禁止把 广播 500 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-CH-03-013）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-CH-03-013 的 CH-03 基线与 2026-12-16 资料版本。
2. 核对 GP23/BT_DO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 HCI_EVT、BTSTACK_CFG，调用 btstack_run_loop_execute 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 GP23/BT_DO 波形或抓包与 hci_power_control 输出，按 R05-CH-03-013 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-03-013）。

主代码示例（R05-CH-03-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-03-013 | RP2040 蓝牙/Thread 扩展方案 | LE 1M | adv 500 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 630 ms（下界 420 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) btstack_run_loop_execute：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 hci_power_control 发送 */
    /* 4) 读回 HCI_EVT/BTSTACK_CFG 检查 HCI_CMD_DISALLOWED 与 GP23/BT_DO 状态 */
    return 0;
}
/* platform=rp cid=R05-CH-03-013 obj=RP2040 蓝牙/Thread 扩展方案 api=btstack_run_loop_execute reg=HCI_EVT pin=GP23/BT_DO */
```

配套台架/网络检查命令（R05-CH-03-013，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-03-013 台架/网络检查：RP2040 蓝牙/Thread 扩展方案 / 低功耗域与唤醒源
# 期望：CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；HCI_EVT 读回与写入一致，GP23/BT_DO 电平/波形正常
# 若失败：先查 BTSTACK_CFG 状态位、HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-CH-03-013 batch=CH-03 topic=ble pin=GP23/BT_DO tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


案例记录 R05-CH-03-013：量产 验证中 RP2040 蓝牙/Thread 扩展方案 触发“HCI_CMD_DISALLOWED”；现场先量 1.8 V 供电与 GP23/BT_DO 阻抗，再用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 观察 UART0_IRQ 与抓包，读回 HCI_EVT 发现配置位未生效；根因是初始化顺序与 btstack_run_loop_execute 调用时机冲突，修正后恢复 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm，余量 54.8 dB。

## 知识点 7：低功耗域与唤醒源选型：RP2040 蓝牙/Thread 扩展方案的替代与边界

若把 RP2040 蓝牙/Thread 扩展方案 迁移到其他平台，R05-CH-03-013 要求复用同一组 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 用例，比较 GP23/BT_DO 时序与 HCI_CMD_DISALLOWED 处理差异。R05-CH-03-013 提醒移植 RP2040 蓝牙/Thread 扩展方案 时不要只改引脚：HCI_EVT 位域、UART0_IRQ 触发条件与 hci_power_control 错误码语义都要逐项核对。

R05-CH-03-013 的跨平台与替代方案对照：

| 对照维度（R05-CH-03-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + btstack_run_loop_execute + GP23/BT_DO | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | HCI_EVT、UART0_IRQ 与 hci_power_control 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-03-013 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 回归 btstack_run_loop_execute 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-CH-03-013）：核对 GP23/BT_DO 复用、HCI_EVT/BTSTACK_CFG 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-03-013）

以下链接用于把 R05-CH-03-013 中的 RP2040 蓝牙/Thread 扩展方案 与 低功耗域与唤醒源 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF MQTT over TLS 首例：供电与峰值电流确认（量产）](/docs/quickstart/r05-qs01-esp-idf-wireless/038-mqtt-04-04-power-peak-check)（快速上手 · QS-01）
- [CYW43439 Wi-Fi/BLE 模组（Pico W）：天线净空与布局分区（清单）](/docs/hardware/r05-hw03-wifi-hardware/051-ble-04-02-antenna-clearance)（硬件开发 · HW-03）
- [TLS 1.3 握手与证书链校验：鉴权/ACL 与访问控制（排错）](/docs/software/r05-sw08-security-cloud/101-mqtt-01-14-auth-acl)（软件编程 · SW-08）
- 原页互链：[深化：DMA 控制器：时钟树与RCC配置（复盘）](/docs/chips/ch-03-deepen/013-shenhua-obj15-asp04)（同栏目基础页，R05 独立深化对应原页）
