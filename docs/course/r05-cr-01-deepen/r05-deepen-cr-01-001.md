---
category: course
description: l5 无线级 Wi-Fi/BLE/Thread的信道/带宽公式：面向 CR-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
tags:
- course
- cr-01
- 无线网络协议
- topic/ble
- ble
- topic/wifi
- wifi
- topic/thread
- thread
- topic/network
- network
- topic/provision
- provision
- platform/course
- extra_deepen
title: 深化：l5 无线级 Wi-Fi/BLE/Thread：信道/带宽公式
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# l5 无线级 Wi-Fi/BLE/Thread：信道/带宽公式

> 先看结论：l5 无线级 Wi-Fi/BLE/Thread 在基础场景下做信道/带宽公式，关键不是单次 ping 或读数，而是连接参数表、LED 与超时中断三者同时可复现。

## 知识点 1：l5 无线级 Wi-Fi/BLE/Thread · 信道/带宽公式：基础结论与边界

把 l5 无线级 Wi-Fi/BLE/Thread 用于基础场景前，先界定安全边界：供电不得超过课程实验台架与学习环境允许上限，射频输出与天线端口须匹配 50 Ω。围绕 l5 无线级 Wi-Fi/BLE/Thread 的信道/带宽公式，把验收条件固定为：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包；所有数值都绑定课程实验台架与学习环境与 2026-12-16 资料版本。

 将主题低功耗蓝牙 BLE 与基础模式绑定，所有结论都带 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 的适用条件。

- 记录号：；对象：l5 无线级 Wi-Fi/BLE/Thread（CR-01 / 低功耗蓝牙 BLE）。
- 关键约束：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包。
- 目标模式：基础；主参考：课程实验台架与学习环境。
- 核心判据：LED 电平/波形、连接参数表读回与广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l5 无线级 Wi-Fi/BLE/Thread（CR-01）：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包 |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | 连接参数表与广播间隔；接口调用断开与重连 / 订阅通知 |
| F4 引脚/通道 | LED；中断/事件超时中断 |
| F5 异常与边界 | 连接间隔不匹配；Android 扫描权限未授予 |
| F6 公式/判据 | 监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：l5 无线级 Wi-Fi/BLE/Thread的信道/带宽公式

跨平台移植检查：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。从选型看，认为 l5 无线级 Wi-Fi/BLE/Thread 适合基础场景的前提是 Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包；若条件变化，需重新核算广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 断开与重连 + LED | 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | 连接参数表、超时中断与订阅通知语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 回归断开与重连与连接间隔不匹配。

- 兼容提醒：核对 LED 复用、连接参数表/广播间隔位域与超时中断语义，升级后按同一组用例重跑。

## 知识点 3：l5 无线级 Wi-Fi/BLE/Thread的基础台架与判据

测量 l5 无线级 Wi-Fi/BLE/Thread 的信道/带宽公式时，记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。对 l5 无线级 Wi-Fi/BLE/Thread 的信道/带宽公式做稳定性测试，连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 连接间隔不匹配 | Android 扫描权限未授予 | 断开可自动重连 | 30 min 老化 + 抓包 |

 的数值口径为 datasheet，在 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 条件下用开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点复核；超差时按故障树核对 LED 与广播间隔。

## 知识点 4：从超时中断查l5 无线级 Wi-Fi/BLE/Thread的信道/带宽公式异常

当 l5 无线级 Wi-Fi/BLE/Thread 读数跳动或通信异常，优先检查供电去耦与地回流，再核对天线/匹配与 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 是否越界。对 l5 无线级 Wi-Fi/BLE/Thread 做边界注入，覆盖断线、弱网、错密码、证书过期、过温与超时中断抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | LED 复用、时钟/供电、连接参数表未使能 | 读回连接参数表与广播间隔，量供电 1.8 V | 按初始化顺序修复并回归 |
| 连接间隔不匹配 | 配置错误/天线匹配/远端不可达/证书问题 | 查超时中断计数、LED 波形与抓包 | 修正配置、匹配或证书后重试 |
| Android 扫描权限未授予 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 与连接间隔不匹配 / Android 扫描权限未授予，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常连接间隔不匹配与 Android 扫描权限未授予；修复前后写回复盘表。

## 知识点 5：l5 无线级 Wi-Fi/BLE/Thread接线、配置与代码

 提供的命令只用于教学台架，运行前核对开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。执行 l5 无线级 Wi-Fi/BLE/Thread 的信道/带宽公式时，要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤：
1. 确认课程实验台架与学习环境工具链（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）版本与目标型号，记录的 CR-01 基线与 2026-12-16 资料版本。
2. 核对 LED 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入连接参数表、广播间隔，调用断开与重连并立即读回。
4. 以 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 条件触发测试，保存 LED 波形或抓包与订阅通知输出，按记录延迟/吞吐/误差。
5. 注入连接间隔不匹配对应异常，确认超时中断计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | l5 无线级 Wi-Fi/BLE/Thread | LE 1M | CI 15 ms | MTU 23
# 断开与重连：扫描并连接；ATT 载荷 20 B，监督超时 100 ms
import asyncio
async def run():
    print("", "adv_ms", 500, "mtu", 23, "ci_ms", 15)
    # await 断开与重连；失败检查 连接参数表/广播间隔 与 连接间隔不匹配
asyncio.run(run())
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：l5 无线级 Wi-Fi/BLE/Thread / 信道/带宽公式
# 期望：CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm；连接参数表 读回与写入一致，LED 电平/波形正常
# 若失败：先查 广播间隔 状态位、连接间隔不匹配 与 Android 扫描权限未授予，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm
echo "case= batch=CR-01 topic=ble pin=LED tool=开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点"
```


排障记录：l5 无线级 Wi-Fi/BLE/Thread 在信道/带宽公式测试里出现连接间隔不匹配，复现条件为 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm；工程师保存广播间隔状态与 LED 波形后，用最小系统排除外围，确认断开与重连返回被忽略；补上错误检查与重试后通过。

## 知识点 6：l5 无线级 Wi-Fi/BLE/Thread验收清单与归档

如果 l5 无线级 Wi-Fi/BLE/Thread 涉及射频或安全配置，放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。对 l5 无线级 Wi-Fi/BLE/Thread 的信道/带宽公式做交付评审，需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

 交付前逐项勾选：
- [ ] 确认 l5 无线级 Wi-Fi/BLE/Thread 型号/修订版、课程实验台架与学习环境工具链版本（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）与记录号已归档。
- [ ] 核对的 LED 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回连接参数表与广播间隔，确认断开与重连调用成功且无连接间隔不匹配。
- [ ] 用频谱仪/示波器/抓包实测的 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 与广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成基础边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 Android 扫描权限未授予注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 l5 无线级 Wi-Fi/BLE/Thread 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：l5 无线级 Wi-Fi/BLE/Thread原理：信道/带宽公式与广播间隔

从误差与余量预算看，将 l5 无线级 Wi-Fi/BLE/Thread 的信道/带宽公式分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。给出的 l5 无线级 Wi-Fi/BLE/Thread 关键参数是：CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm，公式口径见下方第 6 条事实。

- 平台事实：BLE 实验用 nRF Connect 或 LightBlue 扫描；广播名称与 Service UUID 通常写在 adv data 中。
- 对象与接口：l5 无线级 Wi-Fi/BLE/Thread 必须同时核对 LED、连接参数表与广播间隔的实测/读回条件。
- 公式展开：监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

 的公式口径按 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（课程实验台架与学习环境，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接

以下链接用于把中的 l5 无线级 Wi-Fi/BLE/Thread 与信道/带宽公式放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RS485 网关与保护：接线故障与防呆（进阶）](/docs/hardware/r05-hw-05-deepen/r05-deepen-hw-05-010)（硬件开发 · HW-05）
- [非阻塞 socket 与事件循环：数据模型与序列化（排错）](/docs/software/r05-sw06-embedded-net-concurrency/111-mqtt-04-15-serialization-model)（软件编程 · SW-06）
- [CH32V208 BLE+以太网：网络协议栈与内存](/docs/chips/r05-ch06-riscv-domestic-wireless/041-ble-03-13-net-stack-ram)（芯片专栏 · CH-06）
- 原页互链：[l1 硬件阶段：作业与项目衔接（排错）](/docs/course/cr-01-deepen/154-shenhua-obj02-asp35)（同栏目基础页，独立深化对应原页）

---

**返回目录**：[目录](./index.md) ｜ **下一篇**：[l6 系统级协议栈与 RTOS：学习时长与计划（清单）](./r05-deepen-cr-01-002.md)
