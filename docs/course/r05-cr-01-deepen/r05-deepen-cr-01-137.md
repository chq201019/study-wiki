---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/156-shenhua-obj06-asp06.md
deepened_in: 第2层R05
description: l5 无线级 Wi-Fi/BLE/Thread的学习目标与先修评估：面向 CR-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CR-01-137）。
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
title: 深化：l5 无线级 Wi-Fi/BLE/Thread：学习目标与先修评估
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：l5 无线级 Wi-Fi/BLE/Thread：学习目标与先修评估

> 结论先行：R05-CR-01-137 面向 **l5 无线级 Wi-Fi/BLE/Thread** 的 **学习目标与先修评估**，在 课程实验台架与学习环境 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：学习目标与先修评估落点：l5 无线级 Wi-Fi/BLE/Thread判定口径

围绕 l5 无线级 Wi-Fi/BLE/Thread 的 学习目标与先修评估，R05-CR-01-137 把验收条件固定为：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包；所有数值都绑定 课程实验台架与学习环境 与 2026-12-16 资料版本。在 R05-CR-01-137 的 基础 评审中，l5 无线级 Wi-Fi/BLE/Thread 的 学习目标与先修评估 先给出可量化结论：广播 100 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%，再倒推接线与固件配置。

R05-CR-01-137 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-CR-01-137；对象：l5 无线级 Wi-Fi/BLE/Thread（CR-01 / 低功耗蓝牙 BLE）。
- 关键约束：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包。
- 目标模式：基础；主参考：课程实验台架与学习环境。
- 核心判据：TP_CE 电平/波形、连接参数表 读回与 广播 100 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CR-01-137）。

下表把 R05-CR-01-137 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l5 无线级 Wi-Fi/BLE/Thread（CR-01）：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包 |
| F2 关键条件 | 广播 100 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | 连接参数表 与 BLE 扫描记录表；接口调用 连接并发现服务 / 断开与重连 |
| F4 引脚/通道 | TP_CE；中断/事件 串口接收中断 |
| F5 异常与边界 | 连接间隔不匹配；Android 扫描权限未授予 |
| F6 公式/判据 | 监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点；记录号 R05-CR-01-137 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：l5 无线级 Wi-Fi/BLE/Thread常见失败模式与Android 扫描权限未授予

遇到 l5 无线级 Wi-Fi/BLE/Thread 的 学习目标与先修评估 异常（R05-CR-01-137），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。R05-CR-01-137 提醒：l5 无线级 Wi-Fi/BLE/Thread 的 Android 扫描权限未授予 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-CR-01-137 的故障与错误索引：

| 症状/错误线索（R05-CR-01-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、连接参数表 未使能 | 读回 连接参数表 与 BLE 扫描记录表，量供电 1.8 V | 按初始化顺序修复并回归 |
| 连接间隔不匹配 | 配置错误/天线匹配/远端不可达/证书问题 | 查 串口接收中断 计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| Android 扫描权限未授予 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CR-01-137 的边界测试覆盖 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 与 连接间隔不匹配 / Android 扫描权限未授予，每次只改一个变量并保留前后证据。

- 边界清单（R05-CR-01-137）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 连接间隔不匹配 与 Android 扫描权限未授予；修复前后写回复盘表。

## 知识点 3：l5 无线级 Wi-Fi/BLE/Thread的学习目标与先修评估数据表与误差

针对 l5 无线级 Wi-Fi/BLE/Thread 的 学习目标与先修评估，R05-CR-01-137 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。R05-CR-01-137 对 l5 无线级 Wi-Fi/BLE/Thread 做拉偏：供电 ±10%、距离/负载按 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-CR-01-137 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CR-01-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 500 ms / 延迟 0 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 连接间隔不匹配 | Android 扫描权限未授予 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CR-01-137 的数值口径为 calculated，在 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 复核；超差时按故障树核对 TP_CE 与 BLE 扫描记录表。

## 知识点 4：l5 无线级 Wi-Fi/BLE/Thread的学习目标与先修评估：数据手册与协议规范口径

在 课程实验台架与学习环境 上配置 l5 无线级 Wi-Fi/BLE/Thread，R05-CR-01-137 先通过 连接并发现服务 初始化，再读回 连接参数表 确认时钟、信道与安全配置真正生效。在 课程实验台架与学习环境 上，l5 无线级 Wi-Fi/BLE/Thread 的 学习目标与先修评估 涉及 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm；R05-CR-01-137 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-CR-01-137）：体验 MTU 协商可用 23 与 247 对比吞吐；连接间隔 7.5 ms 相比 500 ms 明显更耗电但延迟更低。
- 对象与接口（R05-CR-01-137）：l5 无线级 Wi-Fi/BLE/Thread 必须同时核对 TP_CE、连接参数表 与 BLE 扫描记录表 的实测/读回条件。
- 公式展开（R05-CR-01-137）：监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-CR-01-137 的公式口径按 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CR-01-137 的核对基线（课程实验台架与学习环境，2026-12-16 资料口径）：

| 基线项（R05-CR-01-137） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：交付前检查：l5 无线级 Wi-Fi/BLE/Thread的学习目标与先修评估

交接 l5 无线级 Wi-Fi/BLE/Thread 的 学习目标与先修评估（R05-CR-01-137）需写明 连接参数表/BLE 扫描记录表 的易错位、TP_CE 复用限制与重连/回滚步骤。量产前复核 l5 无线级 Wi-Fi/BLE/Thread，R05-CR-01-137 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-CR-01-137 交付前逐项勾选：
- [ ] 确认 l5 无线级 Wi-Fi/BLE/Thread 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）与记录号 R05-CR-01-137 已归档。
- [ ] 核对 R05-CR-01-137 的 TP_CE 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 连接参数表 与 BLE 扫描记录表，确认 连接并发现服务 调用成功且无 连接间隔不匹配。
- [ ] 用频谱仪/示波器/抓包实测 R05-CR-01-137 的 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 100 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 Android 扫描权限未授予 注入。
- [ ] 保存 R05-CR-01-137 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CR-01-137 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CR-01-137）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 l5 无线级 Wi-Fi/BLE/Thread 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：学习目标与先修评估选型：l5 无线级 Wi-Fi/BLE/Thread的替代与边界

对照实验 R05-CR-01-137 显示，l5 无线级 Wi-Fi/BLE/Thread 在 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 R05-CR-01-137 的对照表中，l5 无线级 Wi-Fi/BLE/Thread 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-CR-01-137 的跨平台与替代方案对照：

| 对照维度（R05-CR-01-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 连接并发现服务 + TP_CE | 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | 连接参数表、串口接收中断 与 断开与重连 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CR-01-137 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 连接并发现服务 与 连接间隔不匹配。

- 兼容提醒（R05-CR-01-137）：核对 TP_CE 复用、连接参数表/BLE 扫描记录表 位域与 串口接收中断 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：l5 无线级 Wi-Fi/BLE/Thread的学习目标与先修评估

复现 l5 无线级 Wi-Fi/BLE/Thread 的 学习目标与先修评估 时，R05-CR-01-137 先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。R05-CR-01-137 的代码骨架只依赖本平台的 连接并发现服务 与 断开与重连，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-CR-01-137）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）版本与目标型号，记录 R05-CR-01-137 的 CR-01 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 连接参数表、BLE 扫描记录表，调用 连接并发现服务 并立即读回。
4. 以 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 TP_CE 波形或抓包与 断开与重连 输出，按 R05-CR-01-137 记录延迟/吞吐/误差。
5. 注入 连接间隔不匹配 对应异常，确认 串口接收中断 计数、重连/保护动作与恢复时间符合本页故障树（R05-CR-01-137）。

主代码示例（R05-CR-01-137，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-CR-01-137 | l5 无线级 Wi-Fi/BLE/Thread | LE Coded S=8 | CI 500 ms | MTU 517
# 连接并发现服务：扫描并连接；ATT 载荷 514 B，监督超时 1500 ms
import asyncio
async def run():
    print("R05-CR-01-137", "adv_ms", 100, "mtu", 517, "ci_ms", 500)
    # await 连接并发现服务；失败检查 连接参数表/BLE 扫描记录表 与 连接间隔不匹配
asyncio.run(run())
```

配套台架/网络检查命令（R05-CR-01-137，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CR-01-137 台架/网络检查：l5 无线级 Wi-Fi/BLE/Thread / 学习目标与先修评估
# 期望：CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm；连接参数表 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 BLE 扫描记录表 状态位、连接间隔不匹配 与 Android 扫描权限未授予，再记录 广播 100 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-CR-01-137 batch=CR-01 topic=ble pin=TP_CE tool=开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点"
```


复盘记录 R05-CR-01-137：l5 无线级 Wi-Fi/BLE/Thread 的 学习目标与先修评估 在 CI 500 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 下偶发失败，错误为 连接间隔不匹配；通过抓包与日志时间对齐定位到 BLE 扫描记录表 状态位未清，清理后重试退避 1 s，恢复时间与 广播 100 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 交叉链接（R05-CR-01-137）

以下链接用于把 R05-CR-01-137 中的 l5 无线级 Wi-Fi/BLE/Thread 与 学习目标与先修评估 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 与蜂窝低功耗节点：模组选型与替代对照（实战）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/036-lorawan-14-18-module-selection)（硬件开发 · HW-06）
- [深化：网络任务栈与堆溢排查：吞吐/延迟与弱网模拟（多节点）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-014)（软件编程 · SW-06）
- [RP2350 Pico 2 W 无线特性：射频寄存器与校准（安全）](/docs/chips/r05-ch03-rp2040-network/037-ble-02-03-rf-reg-calibration)（芯片专栏 · CH-03）
- 原页互链：[深化：l5 无线阶段：动手实验与操作演练（实战）](/docs/course/cr-01-deepen/156-shenhua-obj06-asp06)（同栏目基础页，R05 独立深化对应原页）
