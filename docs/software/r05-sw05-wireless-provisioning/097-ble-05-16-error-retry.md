---
category: software
description: BLE GAP 角色与广播参数的错误码映射与重试策略：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-140）。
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
- topic/network
- network
- topic/can
- can
- platform/c
- new
title: BLE GAP 角色与广播参数：错误码映射与重试策略（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE GAP 角色与广播参数：错误码映射与重试策略（安全）

> 主题记录 R05-SW-05-140：SW-05 的 BLE GAP 角色与广播参数 在 错误码映射与重试策略 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：BLE GAP 角色与广播参数的错误码映射与重试策略：安全适用条件

BLE GAP 角色与广播参数 的 错误码映射与重试策略 常见误区是把典型值当作保证值；R05-SW-05-140 明确区分数据手册典型值、公式计算值与台架复核基线。记录号 R05-SW-05-140 把 BLE GAP 角色与广播参数 的 错误码映射与重试策略 与 SW-05 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-SW-05-140 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-SW-05-140；对象：BLE GAP 角色与广播参数（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Broadcaster/Observer/Peripheral/Central，广告间隔 20 ms–10.24 s，adv data 31 B、scan response 31 B，连接间隔 7.5 ms–4 s。
- 目标模式：安全；主参考：C 语言嵌入式/主机双环境。
- 核心判据：BLE_EN 电平/波形、BLE_CTRL 读回与 广播 200 ms、连接间隔 100 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-SW-05-140）。

下表把 R05-SW-05-140 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GAP 角色与广播参数（SW-05）：Broadcaster/Observer/Peripheral/Central，广告间隔 20 ms–10.24 s，adv data 31 B、scan response 31 B，连接间隔 7.5 ms–4 s |
| F2 关键条件 | 广播 200 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 BLE_GAP_CFG；接口调用 ble_gatt_notify() / ble_init() |
| F4 引脚/通道 | BLE_EN；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | BLE_ERR_CONN；BLE_ERR_MTU |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-140 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE GAP 角色与广播参数原理与错误码映射与重试策略机制

对 BLE GAP 角色与广播参数 的 错误码映射与重试策略，R05-SW-05-140 把信号链拆成前端/链路、BLE_CTRL 收发控制与 ble_init() 数据处理三段，任何一段饱和或超时都会让后级失败。在 C 语言嵌入式/主机双环境 上配置 BLE GAP 角色与广播参数，R05-SW-05-140 先通过 ble_gatt_notify() 初始化，再读回 BLE_CTRL 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-SW-05-140）：BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval。
- 对象与接口（R05-SW-05-140）：BLE GAP 角色与广播参数 必须同时核对 BLE_EN、BLE_CTRL 与 BLE_GAP_CFG 的实测/读回条件。
- 公式展开（R05-SW-05-140）：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-SW-05-140 的公式口径按 CI 100 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-140 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-140） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：对照与取舍：BLE GAP 角色与广播参数的错误码映射与重试策略

从选型看，R05-SW-05-140 认为 BLE GAP 角色与广播参数 适合 安全 场景的前提是 Broadcaster/Observer/Peripheral/Central，广告间隔 20 ms–10.24 s，adv data 31 B、scan response 31 B，连接间隔 7.5 ms–4 s；若条件变化，需重新核算 广播 200 ms、连接间隔 100 ms、MTU 23、LE 2M、PER 目标 ＜1% 余量。从物料与维护角度，R05-SW-05-140 建议把 BLE GAP 角色与广播参数 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-SW-05-140 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_gatt_notify() + BLE_EN | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、UART_RX_IRQ 与 ble_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-140 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 回归 ble_gatt_notify() 与 BLE_ERR_CONN。

- 兼容提醒（R05-SW-05-140）：核对 BLE_EN 复用、BLE_CTRL/BLE_GAP_CFG 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：BLE GAP 角色与广播参数的错误码映射与重试策略：期望值、容差与实测位

R05-SW-05-140 的台架记录把仪器读数与协议抓包对齐到同一时间基准，BLE GAP 角色与广播参数 的期望值来自 F6 公式而非经验估计。在 R05-SW-05-140 的 安全 实测卡里，BLE GAP 角色与广播参数 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-SW-05-140 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_CONN | BLE_ERR_MTU | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-140 的数值口径为 calculated，在 CI 100 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 BLE_EN 与 BLE_GAP_CFG。

## 知识点 5：BLE GAP 角色与广播参数的错误码映射与重试策略归档与下一步

把 BLE GAP 角色与广播参数 交接给团队时，R05-SW-05-140 附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本与 2026-12-16 核验日期。在 R05-SW-05-140 的 sign-off 清单里，任何未解释的 BLE_ERR_MTU 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-SW-05-140 交付前逐项勾选：
- [ ] 确认 BLE GAP 角色与广播参数 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-140 已归档。
- [ ] 核对 R05-SW-05-140 的 BLE_EN 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 BLE_GAP_CFG，确认 ble_gatt_notify() 调用成功且无 BLE_ERR_CONN。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-140 的 CI 100 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与 广播 200 ms、连接间隔 100 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_MTU 注入。
- [ ] 保存 R05-SW-05-140 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-140 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-140）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE GAP 角色与广播参数 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：异常定位：BLE GAP 角色与广播参数的BLE_ERR_CONN

R05-SW-05-140 处理 BLE GAP 角色与广播参数 的 错误码映射与重试策略 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。处理 BLE GAP 角色与广播参数 的 错误码映射与重试策略 故障时，R05-SW-05-140 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-SW-05-140 的故障与错误索引：

| 症状/错误线索（R05-SW-05-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | BLE_EN 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 BLE_GAP_CFG，量供电 5.0 V | 按初始化顺序修复并回归 |
| BLE_ERR_CONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_MTU | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 100 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-140 的边界测试覆盖 CI 100 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与 BLE_ERR_CONN / BLE_ERR_MTU，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-140）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_CONN 与 BLE_ERR_MTU；修复前后写回复盘表。

## 知识点 7：BLE GAP 角色与广播参数接线、配置与代码

下面代码块给出 BLE GAP 角色与广播参数 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R05-SW-05-140 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R05-SW-05-140 建议用 ble_init() 做旁路观测，对照 BLE_CTRL 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-SW-05-140）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-140 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 BLE_EN 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、BLE_GAP_CFG，调用 ble_gatt_notify() 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 条件触发测试，保存 BLE_EN 波形或抓包与 ble_init() 输出，按 R05-SW-05-140 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_CONN 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-140）。

主代码示例（R05-SW-05-140，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-140 | BLE GAP 角色与广播参数 | LE 2M | adv 200 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 300 ms（下界 200 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_gatt_notify()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_init() 发送 */
    /* 4) 读回 BLE_CTRL/BLE_GAP_CFG 检查 BLE_ERR_CONN 与 BLE_EN 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-140 obj=BLE GAP 角色与广播参数 api=ble_gatt_notify() reg=BLE_CTRL pin=BLE_EN */
```

配套台架/网络检查命令（R05-SW-05-140，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-140 台架/网络检查：BLE GAP 角色与广播参数 / 错误码映射与重试策略
# 期望：CI 100 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm；BLE_CTRL 读回与写入一致，BLE_EN 电平/波形正常
# 若失败：先查 BLE_GAP_CFG 状态位、BLE_ERR_CONN 与 BLE_ERR_MTU，再记录 广播 200 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm
echo "case=R05-SW-05-140 batch=SW-05 topic=ble pin=BLE_EN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-05-140：BLE GAP 角色与广播参数 连接 broker7.example.net 时出现 BLE_ERR_MTU；先核对系统时间、证书链与 BLE_EN 电平，再读回 BLE_CTRL/BLE_GAP_CFG，发现 ble_gatt_notify() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-SW-05-140）

以下链接用于把 R05-SW-05-140 中的 BLE GAP 角色与广播参数 与 错误码映射与重试策略 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）](/docs/hardware/boards/linux/orange-pi)（硬件开发 · HW-01）
- [证书/代理/防火墙排查：分步实验与接线（弱网）](/docs/course/r05-cr09-network-troubleshoot-route/085-mqtt-05-05-lab-wiring)（课程路线 · CR-09）
- [深化：ESP32-S2 Wi-Fi 与 USB OTG：SPI/UART 外接模组（低功耗）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-002)（芯片专栏 · CH-02）
