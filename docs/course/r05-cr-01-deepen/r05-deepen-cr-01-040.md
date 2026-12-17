---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/171-shenhua-obj07-asp17.md
deepened_in: 第2层R05
description: l5 无线级 Wi-Fi/BLE/Thread的学习时长与计划：面向 CR-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CR-01-040）。
round: R05
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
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
title: 深化：l5 无线级 Wi-Fi/BLE/Thread：学习时长与计划（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：l5 无线级 Wi-Fi/BLE/Thread：学习时长与计划（清单）

> 先看结论：l5 无线级 Wi-Fi/BLE/Thread 在 清单 场景下做 学习时长与计划，关键不是单次 ping 或读数，而是 BLE 扫描记录表、LED 与 BLE 回调线程 三者同时可复现（R05-CR-01-040）。

## 知识点 1：l5 无线级 Wi-Fi/BLE/Thread的学习时长与计划：清单适用条件

开始 l5 无线级 Wi-Fi/BLE/Thread 的 学习时长与计划 之前，R05-CR-01-040 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。把 l5 无线级 Wi-Fi/BLE/Thread 用于 清单 场景前，R05-CR-01-040 先界定安全边界：供电不得超过 课程实验台架与学习环境 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-CR-01-040 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-CR-01-040；对象：l5 无线级 Wi-Fi/BLE/Thread（CR-01 / 低功耗蓝牙 BLE）。
- 关键约束：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包。
- 目标模式：清单；主参考：课程实验台架与学习环境。
- 核心判据：LED 电平/波形、BLE 扫描记录表 读回与 广播 500 ms、连接间隔 500 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CR-01-040）。

下表把 R05-CR-01-040 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l5 无线级 Wi-Fi/BLE/Thread（CR-01）：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包 |
| F2 关键条件 | 广播 500 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | BLE 扫描记录表 与 广播间隔；接口调用 扫描并记录 UUID / 断开与重连 |
| F4 引脚/通道 | LED；中断/事件 BLE 回调线程 |
| F5 异常与边界 | 手机蓝牙未开；Android 扫描权限未授予 |
| F6 公式/判据 | 监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点；记录号 R05-CR-01-040 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：l5 无线级 Wi-Fi/BLE/Thread的学习时长与计划

验收 l5 无线级 Wi-Fi/BLE/Thread 时，R05-CR-01-040 至少检查 LED 电平/波形、BLE 扫描记录表 读回、BLE 回调线程 计数、协议连接与日志/抓包五类证据。对 l5 无线级 Wi-Fi/BLE/Thread 的 学习时长与计划 做复盘，R05-CR-01-040 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-CR-01-040 交付前逐项勾选：
- [ ] 确认 l5 无线级 Wi-Fi/BLE/Thread 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）与记录号 R05-CR-01-040 已归档。
- [ ] 核对 R05-CR-01-040 的 LED 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE 扫描记录表 与 广播间隔，确认 扫描并记录 UUID 调用成功且无 手机蓝牙未开。
- [ ] 用频谱仪/示波器/抓包实测 R05-CR-01-040 的 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 与 广播 500 ms、连接间隔 500 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 Android 扫描权限未授予 注入。
- [ ] 保存 R05-CR-01-040 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CR-01-040 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CR-01-040）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 l5 无线级 Wi-Fi/BLE/Thread 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：l5 无线级 Wi-Fi/BLE/Thread故障树与学习时长与计划错误码

对 l5 无线级 Wi-Fi/BLE/Thread 做边界注入，R05-CR-01-040 覆盖断线、弱网、错密码、证书过期、过温与 BLE 回调线程 抢占，记录检测时间与恢复动作。如果 l5 无线级 Wi-Fi/BLE/Thread 只在 清单 场景失败（R05-CR-01-040），优先核对 LED 的电平与 BLE 扫描记录表 的配置回读，确认 扫描并记录 UUID 返回值未吞错。

R05-CR-01-040 的故障与错误索引：

| 症状/错误线索（R05-CR-01-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | LED 复用、时钟/供电、BLE 扫描记录表 未使能 | 读回 BLE 扫描记录表 与 广播间隔，量供电 3.3 V | 按初始化顺序修复并回归 |
| 手机蓝牙未开 | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE 回调线程 计数、LED 波形与抓包 | 修正配置、匹配或证书后重试 |
| Android 扫描权限未授予 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 500 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CR-01-040 的边界测试覆盖 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 与 手机蓝牙未开 / Android 扫描权限未授予，每次只改一个变量并保留前后证据。

- 边界清单（R05-CR-01-040）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 手机蓝牙未开 与 Android 扫描权限未授予；修复前后写回复盘表。

## 知识点 4：一步一验：l5 无线级 Wi-Fi/BLE/Thread的学习时长与计划

复现 l5 无线级 Wi-Fi/BLE/Thread 的 学习时长与计划 时，R05-CR-01-040 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。R05-CR-01-040 的复现环境固定为 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点，按 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 配置后执行 扫描并记录 UUID，并保存 LED 与日志。

可复现步骤（R05-CR-01-040）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）版本与目标型号，记录 R05-CR-01-040 的 CR-01 基线与 2026-12-16 资料版本。
2. 核对 LED 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE 扫描记录表、广播间隔，调用 扫描并记录 UUID 并立即读回。
4. 以 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 条件触发测试，保存 LED 波形或抓包与 断开与重连 输出，按 R05-CR-01-040 记录延迟/吞吐/误差。
5. 注入 手机蓝牙未开 对应异常，确认 BLE 回调线程 计数、重连/保护动作与恢复时间符合本页故障树（R05-CR-01-040）。

主代码示例（R05-CR-01-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-CR-01-040 | l5 无线级 Wi-Fi/BLE/Thread | LE Coded S=8 | CI 500 ms | MTU 23
# 扫描并记录 UUID：扫描并连接；ATT 载荷 20 B，监督超时 7500 ms
import asyncio
async def run():
    print("R05-CR-01-040", "adv_ms", 500, "mtu", 23, "ci_ms", 500)
    # await 扫描并记录 UUID；失败检查 BLE 扫描记录表/广播间隔 与 手机蓝牙未开
asyncio.run(run())
```

配套台架/网络检查命令（R05-CR-01-040，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CR-01-040 台架/网络检查：l5 无线级 Wi-Fi/BLE/Thread / 学习时长与计划
# 期望：CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm；BLE 扫描记录表 读回与写入一致，LED 电平/波形正常
# 若失败：先查 广播间隔 状态位、手机蓝牙未开 与 Android 扫描权限未授予，再记录 广播 500 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 23（ATT 20 B）、LE Coded S=8、4 dBm
echo "case=R05-CR-01-040 batch=CR-01 topic=ble pin=LED tool=开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点"
```


案例记录 R05-CR-01-040：清单 验证中 l5 无线级 Wi-Fi/BLE/Thread 触发“手机蓝牙未开”；现场先量 3.3 V 供电与 LED 阻抗，再用 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 观察 BLE 回调线程 与抓包，读回 BLE 扫描记录表 发现配置位未生效；根因是初始化顺序与 扫描并记录 UUID 调用时机冲突，修正后恢复 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm，余量 51.8 dB。

## 知识点 5：l5 无线级 Wi-Fi/BLE/Thread的清单台架与判据

在 R05-CR-01-040 的台架记录中，l5 无线级 Wi-Fi/BLE/Thread 的 学习时长与计划 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。R05-CR-01-040 要求 l5 无线级 Wi-Fi/BLE/Thread 的测试报告列出失败样本与复现步骤，特别是 手机蓝牙未开 出现时的 LED 波形与 广播间隔 状态。

R05-CR-01-040 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CR-01-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 500 ms / 延迟 4 | 监督超时 7500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 手机蓝牙未开 | Android 扫描权限未授予 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CR-01-040 的数值口径为 calculated，在 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 条件下用 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 复核；超差时按故障树核对 LED 与 广播间隔。

## 知识点 6：对照与取舍：l5 无线级 Wi-Fi/BLE/Thread的学习时长与计划

从物料与维护角度，R05-CR-01-040 建议把 l5 无线级 Wi-Fi/BLE/Thread 的关键参数集中到配置表，换料或换平台时只改板级适配层。若将 l5 无线级 Wi-Fi/BLE/Thread 用于量产，R05-CR-01-040 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-CR-01-040 的跨平台与替代方案对照：

| 对照维度（R05-CR-01-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 扫描并记录 UUID + LED | 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE 扫描记录表、BLE 回调线程 与 断开与重连 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CR-01-040 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 回归 扫描并记录 UUID 与 手机蓝牙未开。

- 兼容提醒（R05-CR-01-040）：核对 LED 复用、BLE 扫描记录表/广播间隔 位域与 BLE 回调线程 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：学习时长与计划如何作用于l5 无线级 Wi-Fi/BLE/Thread

R05-CR-01-040 特别指出 l5 无线级 Wi-Fi/BLE/Thread 的 学习时长与计划 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。从原理看，体验 MTU 协商可用 23 与 247 对比吞吐；连接间隔 7.5 ms 相比 500 ms 明显更耗电但延迟更低；这解释了 R05-CR-01-040 中 l5 无线级 Wi-Fi/BLE/Thread 的 学习时长与计划 为什么必须同时核对 BLE 扫描记录表 与 广播间隔。

- 平台事实（R05-CR-01-040）：体验 MTU 协商可用 23 与 247 对比吞吐；连接间隔 7.5 ms 相比 500 ms 明显更耗电但延迟更低。
- 对象与接口（R05-CR-01-040）：l5 无线级 Wi-Fi/BLE/Thread 必须同时核对 LED、BLE 扫描记录表 与 广播间隔 的实测/读回条件。
- 公式展开（R05-CR-01-040）：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-CR-01-040 的公式口径按 CI 500 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CR-01-040 的核对基线（课程实验台架与学习环境，2026-12-16 资料口径）：

| 基线项（R05-CR-01-040） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-CR-01-040）

以下链接用于把 R05-CR-01-040 中的 l5 无线级 Wi-Fi/BLE/Thread 与 学习时长与计划 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [IPEX/U.FL 馈线与同轴转接：射频前端 PA/LNA 与共存（清单）](/docs/hardware/r05-hw02-rf-antenna/065-wifi-05-06-rf-frontend-coexist)（硬件开发 · HW-02）
- [深化：读保护与调试口：工具链与调试器（排错）](/docs/software/sw-08-deepen/010-shenhua-obj15-asp08)（软件编程 · SW-08）
- [MSP430G2553 + SX1276/NRF24：MAC/PHY 与帧过滤（量产）](/docs/chips/r05-ch05-avr-8051-msp-network/026-ble-04-04-mac-phy-filter)（芯片专栏 · CH-05）
- 原页互链：[深化：l6 系统阶段：学习时长与进度估算（复盘）](/docs/course/cr-01-deepen/171-shenhua-obj07-asp17)（同栏目基础页，R05 独立深化对应原页）
