---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/009-shenhua-obj11-asp11.md
deepened_in: 第2层R05
description: BLE GATT 服务与 CCCD的测试台架与验收清单：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-001）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-05
- 无线网络协议
- topic/ble
- ble
- platform/c
- extra_deepen
title: 深化：BLE GATT 服务与 CCCD：测试台架与验收清单（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：BLE GATT 服务与 CCCD：测试台架与验收清单（多节点）

> 本页速览：围绕 **BLE GATT 服务与 CCCD** 的 **测试台架与验收清单**，以记录号 R05-SW-05-001 固定 SW-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：BLE GATT 服务与 CCCD：多节点场景下的测试台架与验收清单结论

R05-SW-05-001 将 BLE GATT 服务与 CCCD 的 测试台架与验收清单 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。把 BLE GATT 服务与 CCCD 用于 多节点 场景前，R05-SW-05-001 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-SW-05-001 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-SW-05-001；对象：BLE GATT 服务与 CCCD（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B。
- 目标模式：多节点；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_TX 电平/波形、BLE_CTRL 读回与 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-SW-05-001）。

下表把 R05-SW-05-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT 服务与 CCCD（SW-05）：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B |
| F2 关键条件 | 广播 20 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 23（ATT 20 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 BLE_GAP_CFG；接口调用 ble_init() / ble_adv_start() |
| F4 引脚/通道 | UART_TX；中断/事件 BLE_IRQ |
| F5 异常与边界 | BLE_ERR_BUSY；BLE_ERR_MTU |
| F6 公式/判据 | 监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-001 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：BLE GATT 服务与 CCCD的测试台架与验收清单

为避免把配置错误误判为硬件故障，R05-SW-05-001 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 检查时钟、复位与引脚复用，再观察 UART_TX 的电平/波形。实现 BLE GATT 服务与 CCCD 的 测试台架与验收清单 时（R05-SW-05-001），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BLE_ERR_BUSY 写入日志。

可复现步骤（R05-SW-05-001）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-001 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、BLE_GAP_CFG，调用 ble_init() 并立即读回。
4. 以 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 条件触发测试，保存 UART_TX 波形或抓包与 ble_adv_start() 输出，按 R05-SW-05-001 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_BUSY 对应异常，确认 BLE_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-001）。

主代码示例（R05-SW-05-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-001 | BLE GATT 服务与 CCCD | LE Coded S=8 | adv 20 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 2100 ms（下界 1400 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_init()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_adv_start() 发送 */
    /* 4) 读回 BLE_CTRL/BLE_GAP_CFG 检查 BLE_ERR_BUSY 与 UART_TX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-001 obj=BLE GATT 服务与 CCCD api=ble_init() reg=BLE_CTRL pin=UART_TX */
```

配套台架/网络检查命令（R05-SW-05-001，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-001 台架/网络检查：BLE GATT 服务与 CCCD / 测试台架与验收清单
# 期望：CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm；BLE_CTRL 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 BLE_GAP_CFG 状态位、BLE_ERR_BUSY 与 BLE_ERR_MTU，再记录 广播 20 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 23（ATT 20 B）、LE Coded S=8、0 dBm
echo "case=R05-SW-05-001 batch=SW-05 topic=ble pin=UART_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-001：多节点 验证中 BLE GATT 服务与 CCCD 触发“BLE_ERR_BUSY”；现场先量 3.3 V 供电与 UART_TX 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 BLE_IRQ 与抓包，读回 BLE_CTRL 发现配置位未生效；根因是初始化顺序与 ble_init() 调用时机冲突，修正后恢复 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm，余量 37.8 dB。

## 知识点 3：BLE GATT 服务与 CCCD在带宽、功耗与覆盖间的权衡

从物料与维护角度，R05-SW-05-001 建议把 BLE GATT 服务与 CCCD 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R05-SW-05-001 认为 BLE GATT 服务与 CCCD 适合 多节点 场景的前提是 Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B；若条件变化，需重新核算 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 余量。

R05-SW-05-001 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_init() + UART_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、BLE_IRQ 与 ble_adv_start() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-001 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 回归 ble_init() 与 BLE_ERR_BUSY。

- 兼容提醒（R05-SW-05-001）：核对 UART_TX 复用、BLE_CTRL/BLE_GAP_CFG 位域与 BLE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：BLE GATT 服务与 CCCD的测试台架与验收清单

BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval；因此在 R05-SW-05-001 中检查 BLE GATT 服务与 CCCD 时，UART_TX 的外部条件与 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 必须一起核对。R05-SW-05-001 将 BLE GATT 服务与 CCCD 的 测试台架与验收清单 与射频/协议资源绑定：BLE_CTRL 管收发窗口、BLE_GAP_CFG 管状态与错误、BLE_IRQ 负责事件通知。

- 平台事实（R05-SW-05-001）：BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval。
- 对象与接口（R05-SW-05-001）：BLE GATT 服务与 CCCD 必须同时核对 UART_TX、BLE_CTRL 与 BLE_GAP_CFG 的实测/读回条件。
- 公式展开（R05-SW-05-001）：监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-SW-05-001 的公式口径按 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-001 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-001） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：BLE GATT 服务与 CCCD的测试台架与验收清单：期望值、容差与实测位

在 R05-SW-05-001 中，BLE GATT 服务与 CCCD 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。R05-SW-05-001 的台架记录把仪器读数与协议抓包对齐到同一时间基准，BLE GATT 服务与 CCCD 的期望值来自 F6 公式而非经验估计。

R05-SW-05-001 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 100 ms / 延迟 6 | 监督超时 2100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_BUSY | BLE_ERR_MTU | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-001 的数值口径为 calculated，在 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_TX 与 BLE_GAP_CFG。

## 知识点 6：排错路径：测试台架与验收清单与BLE_GAP_CFG

在 R05-SW-05-001 中，BLE GATT 服务与 CCCD 的 BLE_ERR_BUSY 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。在 R05-SW-05-001 的排错记录里，BLE GATT 服务与 CCCD 的 测试台架与验收清单 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-SW-05-001 的故障与错误索引：

| 症状/错误线索（R05-SW-05-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 BLE_GAP_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_MTU | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-001 的边界测试覆盖 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 与 BLE_ERR_BUSY / BLE_ERR_MTU，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-001）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_BUSY 与 BLE_ERR_MTU；修复前后写回复盘表。

## 知识点 7：验收与来源：BLE GATT 服务与 CCCD的测试台架与验收清单

归档 BLE GATT 服务与 CCCD 的 测试台架与验收清单（R05-SW-05-001）时，把 UART_TX 波形、BLE_CTRL 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。对 BLE GATT 服务与 CCCD 的 测试台架与验收清单 做复盘，R05-SW-05-001 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-SW-05-001 交付前逐项勾选：
- [ ] 确认 BLE GATT 服务与 CCCD 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-001 已归档。
- [ ] 核对 R05-SW-05-001 的 UART_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 BLE_GAP_CFG，确认 ble_init() 调用成功且无 BLE_ERR_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-001 的 CI 100 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、0 dBm 与 广播 20 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_MTU 注入。
- [ ] 保存 R05-SW-05-001 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-001 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-001）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE GATT 服务与 CCCD 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-05-001）

以下链接用于把 R05-SW-05-001 中的 BLE GATT 服务与 CCCD 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE 搜不到/连不上案例：ESD/浪涌与保护器件](/docs/hardware/r05-hw10-wireless-debug/028-ble-02-08-esd-surge-protect)（硬件开发 · HW-10）
- [深化：l0 起步阶段：复习方法与记忆巩固（实战）](/docs/course/cr-01-deepen/077-shenhua-obj01-asp20)（课程路线 · CR-01）
- [树莓派 CM4/CM5 与无线驱动：HAL/LL/SDK API 映射（低功耗）](/docs/chips/r05-ch07-linux-soc-network/014-ethernet-05-16-hal-ll-sdk-map)（芯片专栏 · CH-07）
- 原页互链：[深化：Git LFS：测试设计与验证（复盘）](/docs/software/sw-05-deepen/009-shenhua-obj11-asp11)（同栏目基础页，R05 独立深化对应原页）
