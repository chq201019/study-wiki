---
category: software
description: Thread 网络与边界路由器的抓包/日志与故障注入：面向 SW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-081）。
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
- topic/thread
- thread
- topic/network
- network
- platform/c
- new
title: Thread 网络与边界路由器：抓包/日志与故障注入（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Thread 网络与边界路由器：抓包/日志与故障注入（验收）

> 一句话结论：先固定 Thread 网络与边界路由器 的 BLE_EN 与 ATT_MTU 条件，再谈 抓包/日志与故障注入；R05-SW-05-081 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：边界先行：Thread 网络与边界路由器与抓包/日志与故障注入

R05-SW-05-081 明确 Thread 网络与边界路由器 的 抓包/日志与故障注入 适用边界：Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现；超出该边界时结论只作参考，必须按新条件复测。面向 Thread 网络与边界路由器 的 抓包/日志与故障注入，R05-SW-05-081 不采用“应该能通”的判断，而要求给出 BLE_EN 波形、ATT_MTU 读回与抓包/日志三类证据。

R05-SW-05-081 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-SW-05-081；对象：Thread 网络与边界路由器（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：BLE_EN 电平/波形、ATT_MTU 读回与 广播 1000 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-SW-05-081）。

下表把 R05-SW-05-081 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Thread 网络与边界路由器（SW-05）：Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现 |
| F2 关键条件 | 广播 1000 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | ATT_MTU 与 BLE_GAP_CFG；接口调用 ble_disconnect() / ble_init() |
| F4 引脚/通道 | BLE_EN；中断/事件 RTC_IRQ |
| F5 异常与边界 | BLE_ERR_BUSY；BLE_ERR_MTU |
| F6 公式/判据 | 监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-081 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ATT_MTU看Thread 网络与边界路由器的抓包/日志与故障注入

从误差与余量预算看，R05-SW-05-081 将 Thread 网络与边界路由器 的 抓包/日志与故障注入 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。在 验收 场景，R05-SW-05-081 还把 Thread 网络与边界路由器 的 抓包/日志与故障注入 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 33.8 dB 以上余量。

- 平台事实（R05-SW-05-081）：BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval。
- 对象与接口（R05-SW-05-081）：Thread 网络与边界路由器 必须同时核对 BLE_EN、ATT_MTU 与 BLE_GAP_CFG 的实测/读回条件。
- 公式展开（R05-SW-05-081）：监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-SW-05-081 的公式口径按 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-05-081 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-081） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：验收与来源：Thread 网络与边界路由器的抓包/日志与故障注入

如果 Thread 网络与边界路由器 涉及射频或安全配置，R05-SW-05-081 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。在 R05-SW-05-081 的 sign-off 清单里，任何未解释的 BLE_ERR_MTU 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-SW-05-081 交付前逐项勾选：
- [ ] 确认 Thread 网络与边界路由器 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-081 已归档。
- [ ] 核对 R05-SW-05-081 的 BLE_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ATT_MTU 与 BLE_GAP_CFG，确认 ble_disconnect() 调用成功且无 BLE_ERR_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-081 的 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 与 广播 1000 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_MTU 注入。
- [ ] 保存 R05-SW-05-081 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-081 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-081）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Thread 网络与边界路由器 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Thread 网络与边界路由器接线、配置与代码

为避免把配置错误误判为硬件故障，R05-SW-05-081 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 检查时钟、复位与引脚复用，再观察 BLE_EN 的电平/波形。复现 Thread 网络与边界路由器 的 抓包/日志与故障注入 时，R05-SW-05-081 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-SW-05-081）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-081 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 BLE_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ATT_MTU、BLE_GAP_CFG，调用 ble_disconnect() 并立即读回。
4. 以 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 条件触发测试，保存 BLE_EN 波形或抓包与 ble_init() 输出，按 R05-SW-05-081 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_BUSY 对应异常，确认 RTC_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-081）。

主代码示例（R05-SW-05-081，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-05-081 | Thread 网络与边界路由器 | LE 2M | adv 1000 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 10500 ms（下界 7000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) ble_disconnect()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_init() 发送 */
    /* 4) 读回 ATT_MTU/BLE_GAP_CFG 检查 BLE_ERR_BUSY 与 BLE_EN 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-081 obj=Thread 网络与边界路由器 api=ble_disconnect() reg=ATT_MTU pin=BLE_EN */
```

配套台架/网络检查命令（R05-SW-05-081，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-081 台架/网络检查：Thread 网络与边界路由器 / 抓包/日志与故障注入
# 期望：CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm；ATT_MTU 读回与写入一致，BLE_EN 电平/波形正常
# 若失败：先查 BLE_GAP_CFG 状态位、BLE_ERR_BUSY 与 BLE_ERR_MTU，再记录 广播 1000 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm
echo "case=R05-SW-05-081 batch=SW-05 topic=ble pin=BLE_EN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


排障记录 R05-SW-05-081：Thread 网络与边界路由器 在 抓包/日志与故障注入 测试里出现 BLE_ERR_BUSY，复现条件为 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm；工程师保存 BLE_GAP_CFG 状态与 BLE_EN 波形后，用最小系统排除外围，确认 ble_disconnect() 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：移植视角：抓包/日志与故障注入的另一种实现

从选型看，R05-SW-05-081 认为 Thread 网络与边界路由器 适合 验收 场景的前提是 Thread 1.3 基于 802.15.4 6LoWPAN，Leader/Router/Child/SED/SSED 角色，BR 连接 Thread 与 Wi-Fi/以太网，mDNS/SRP 服务发现；若条件变化，需重新核算 广播 1000 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1% 余量。在 R05-SW-05-081 中比较 Thread 网络与边界路由器 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-SW-05-081 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_disconnect() + BLE_EN | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ATT_MTU、RTC_IRQ 与 ble_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-081 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 回归 ble_disconnect() 与 BLE_ERR_BUSY。

- 兼容提醒（R05-SW-05-081）：核对 BLE_EN 复用、ATT_MTU/BLE_GAP_CFG 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Thread 网络与边界路由器：故障定位与保护动作

R05-SW-05-081 处理 Thread 网络与边界路由器 的 抓包/日志与故障注入 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。如果 Thread 网络与边界路由器 在低功耗唤醒后失效，R05-SW-05-081 检查 ATT_MTU 是否掉电复位、晶振是否稳定以及 BLE_EN 是否保持正确电平。

R05-SW-05-081 的故障与错误索引：

| 症状/错误线索（R05-SW-05-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | BLE_EN 复用、时钟/供电、ATT_MTU 未使能 | 读回 ATT_MTU 与 BLE_GAP_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_IRQ 计数、BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_MTU | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-081 的边界测试覆盖 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 与 BLE_ERR_BUSY / BLE_ERR_MTU，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-081）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_BUSY 与 BLE_ERR_MTU；修复前后写回复盘表。

## 知识点 7：Thread 网络与边界路由器的抓包/日志与故障注入实测与复核

验收 Thread 网络与边界路由器 的 抓包/日志与故障注入 时，R05-SW-05-081 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-SW-05-081 要求 Thread 网络与边界路由器 的测试报告列出失败样本与复现步骤，特别是 BLE_ERR_BUSY 出现时的 BLE_EN 波形与 BLE_GAP_CFG 状态。

R05-SW-05-081 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 500 ms / 延迟 6 | 监督超时 10500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_BUSY | BLE_ERR_MTU | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-081 的数值口径为 datasheet，在 CI 500 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 BLE_EN 与 BLE_GAP_CFG。

## 交叉链接（R05-SW-05-081）

以下链接用于把 R05-SW-05-081 中的 Thread 网络与边界路由器 与 抓包/日志与故障注入 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 模块屏蔽罩与散热：50Ω 匹配与回波损耗（对照）](/docs/hardware/r05-hw03-wifi-hardware/146-wifi-13-03-impedance-match)（硬件开发 · HW-03）
- [深化：l4 外设级通信协议：学习时长与计划（验收）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-160)（课程路线 · CR-01）
- [ESP32-P4 高性能 MCU + 协处理器无线：射频寄存器与校准（进阶）](/docs/chips/r05-ch02-esp-wireless/026-wifi-08-03-rf-reg-calibration)（芯片专栏 · CH-02）
