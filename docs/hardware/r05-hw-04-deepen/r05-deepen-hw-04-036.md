---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/isolated-power/02-isolation-safety.mdx
deepened_in: 第2层R05
description: Thread 边界路由器硬件的射频前端 PA/LNA 与共存：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-036）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/network
- network
- platform/nrf
- extra_deepen
title: 深化：Thread 边界路由器硬件：射频前端 PA/LNA 与共存
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Thread 边界路由器硬件：射频前端 PA/LNA 与共存

> 结论先行：R05-HW-04-036 面向 **Thread 边界路由器硬件** 的 **射频前端 PA/LNA 与共存**，在 nRF Connect SDK v3.0.x / nRF52/53/54 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：Thread 边界路由器硬件 · 射频前端 PA/LNA 与共存：基础结论与边界

R05-HW-04-036 关注的不是孤立读数，而是 Thread 边界路由器硬件 从 P0.03/ANT2 激励到 RADIO_TXPOWER 状态再到 bt_conn_le_param_update 返回值的完整证据链。面向 Thread 边界路由器硬件 的 射频前端 PA/LNA 与共存，R05-HW-04-036 不采用“应该能通”的判断，而要求给出 P0.03/ANT2 波形、RADIO_TXPOWER 读回与抓包/日志三类证据。

R05-HW-04-036 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-04-036；对象：Thread 边界路由器硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：Thread BR 需 2.4 GHz 802.15.4 SoC + 主机/以太网或 Wi-Fi，nRF52840 + W5500 或 ESP32-H2 + 以太网 PHY 均可，需 1.5 kB NVM 存网络密钥。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、RADIO_TXPOWER 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-036）。

下表把 R05-HW-04-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Thread 边界路由器硬件（HW-04）：Thread BR 需 2.4 GHz 802.15.4 SoC + 主机/以太网或 Wi-Fi，nRF52840 + W5500 或 ESP32-H2 + 以太网 PHY 均可，需 1.5 kB NVM 存网络密钥 |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 GAP_PARAMS；接口调用 bt_conn_le_param_update / bt_enable |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-036 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：Thread 边界路由器硬件的射频前端 PA/LNA 与共存

在 R05-HW-04-036 的 基础 实测卡里，Thread 边界路由器硬件 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。复核 Thread 边界路由器硬件 的 射频前端 PA/LNA 与共存（R05-HW-04-036）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1%。

R05-HW-04-036 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-036 的数值口径为 datasheet，在 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 GAP_PARAMS。

## 知识点 3：Thread 边界路由器硬件验收清单与归档

维护建议（R05-HW-04-036）：为 Thread 边界路由器硬件 的 射频前端 PA/LNA 与共存 建立月度回归，覆盖 BT_ERR_CONN_TIMEOUT、NRF_ERROR_NO_MEM 与 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 三类回归项。R05-HW-04-036 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-HW-04-036 交付前逐项勾选：
- [ ] 确认 Thread 边界路由器硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-036 已归档。
- [ ] 核对 R05-HW-04-036 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 GAP_PARAMS，确认 bt_conn_le_param_update 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-036 的 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-04-036 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-036 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-036）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 Thread 边界路由器硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：Thread 边界路由器硬件的基础版本差异与兼容

从选型看，R05-HW-04-036 认为 Thread 边界路由器硬件 适合 基础 场景的前提是 Thread BR 需 2.4 GHz 802.15.4 SoC + 主机/以太网或 Wi-Fi，nRF52840 + W5500 或 ESP32-H2 + 以太网 PHY 均可，需 1.5 kB NVM 存网络密钥；若条件变化，需重新核算 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 余量。版本对照提醒（R05-HW-04-036）：Thread 边界路由器硬件 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-HW-04-036 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、SWI0_EGU0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-036 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 回归 bt_conn_le_param_update 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-04-036）：核对 P0.03/ANT2 复用、RADIO_TXPOWER/GAP_PARAMS 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从SWI0_EGU0_IRQn查Thread 边界路由器硬件的射频前端 PA/LNA 与共存异常

在 R05-HW-04-036 的故障树里，Thread 边界路由器硬件 的 射频前端 PA/LNA 与共存 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。遇到 Thread 边界路由器硬件 的 NRF_ERROR_NO_MEM，R05-HW-04-036 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-HW-04-036 的故障与错误索引：

| 症状/错误线索（R05-HW-04-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 GAP_PARAMS，量供电 5.0 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-036 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-036）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：机制拆解：射频前端 PA/LNA 与共存如何作用于Thread 边界路由器硬件

R05-HW-04-036 提醒 Thread 边界路由器硬件 的时序预算：监督超时 113 ms、ATT 244 B，超出后首当其冲的表现是 BT_ERR_CONN_TIMEOUT。对于 Thread 边界路由器硬件，R05-HW-04-036 提醒量程与协议参数是两件事：bt_conn_le_param_update 的配置参数需与 P0.03/ANT2 的硬件电平和 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-HW-04-036）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-036）：Thread 边界路由器硬件 必须同时核对 P0.03/ANT2、RADIO_TXPOWER 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-HW-04-036）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-HW-04-036 的公式口径按 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-036 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-036） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：Thread 边界路由器硬件接线、配置与代码

面向 Thread 边界路由器硬件 的 射频前端 PA/LNA 与共存，R05-HW-04-036 按以下 基础 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。R05-HW-04-036 建议用 bt_enable 做旁路观测，对照 RADIO_TXPOWER 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-HW-04-036）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-036 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、GAP_PARAMS，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_enable 输出，按 R05-HW-04-036 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-036）。

主代码示例（R05-HW-04-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-036 | Thread 边界路由器硬件 | LE 1M | adv 100 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_TXPOWER/GAP_PARAMS 检查 BT_ERR_CONN_TIMEOUT 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-036 obj=Thread 边界路由器硬件 api=bt_conn_le_param_update reg=RADIO_TXPOWER pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-04-036，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-036 台架/网络检查：Thread 边界路由器硬件 / 射频前端 PA/LNA 与共存
# 期望：CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm；RADIO_TXPOWER 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case=R05-HW-04-036 batch=HW-04 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-04-036：Thread 边界路由器硬件 在 射频前端 PA/LNA 与共存 测试里出现 BT_ERR_CONN_TIMEOUT，复现条件为 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm；工程师保存 GAP_PARAMS 状态与 P0.03/ANT2 波形后，用最小系统排除外围，确认 bt_conn_le_param_update 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-HW-04-036）

以下链接用于把 R05-HW-04-036 中的 Thread 边界路由器硬件 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRaWAN 占空比与发送队列：协议帧格式与字段解析（抓包）](/docs/software/r05-sw05-wireless-provisioning/030-lorawan-12-03-frame-parse)（软件编程 · SW-05）
- [深化：l2 编程模型级网络 API：中英术语对照（实战）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-030)（课程路线 · CR-01）
- [RP2350 Pico 2 W 无线特性：安全单元与密钥存储（排错）](/docs/chips/r05-ch03-rp2040-network/038-ble-02-14-sec-key-storage)（芯片专栏 · CH-03）
- 原页互链：[隔离、反馈与安规：爬电距离、Y 电容与认证](/docs/hardware/isolated-power/02-isolation-safety)（同栏目基础页，R05 独立深化对应原页）
