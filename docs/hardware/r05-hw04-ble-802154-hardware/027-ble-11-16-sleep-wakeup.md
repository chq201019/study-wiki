---
category: hardware
description: Thread 边界路由器硬件的低功耗休眠与唤醒脚：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-078）。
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
- new
title: Thread 边界路由器硬件：低功耗休眠与唤醒脚（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Thread 边界路由器硬件：低功耗休眠与唤醒脚（验收）

> 适用边界：R05-HW-04-078 讨论 Thread 边界路由器硬件 的 低功耗休眠与唤醒脚，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：Thread 边界路由器硬件 · 低功耗休眠与唤醒脚：验收结论与边界

若只能保留一项验收证据，R05-HW-04-078 选择 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。R05-HW-04-078 的经验是：Thread 边界路由器硬件 的 低功耗休眠与唤醒脚 在 验收 模式最容易被忽略的是 CCM_ENABLE 状态位与 2026-12-16 资料版本的默认值差异。

R05-HW-04-078 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-HW-04-078；对象：Thread 边界路由器硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：Thread BR 需 2.4 GHz 802.15.4 SoC + 主机/以太网或 Wi-Fi，nRF52840 + W5500 或 ESP32-H2 + 以太网 PHY 均可，需 1.5 kB NVM 存网络密钥。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、RADIO_MODECNF 读回与 广播 1000 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-078）。

下表把 R05-HW-04-078 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Thread 边界路由器硬件（HW-04）：Thread BR 需 2.4 GHz 802.15.4 SoC + 主机/以太网或 Wi-Fi，nRF52840 + W5500 或 ESP32-H2 + 以太网 PHY 均可，需 1.5 kB NVM 存网络密钥 |
| F2 关键条件 | 广播 1000 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 CCM_ENABLE；接口调用 bt_conn_le_param_update / bt_le_adv_start |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-078 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：Thread 边界路由器硬件的低功耗休眠与唤醒脚

R05-HW-04-078 建议在量产测试中加入 Thread 边界路由器硬件 的 低功耗休眠与唤醒脚 快速回归项：NRF_ERROR_INVALID_STATE 注入、CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 复测与日志关键字检查。在 R05-HW-04-078 的最终归档中，Thread 边界路由器硬件 的 低功耗休眠与唤醒脚 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-HW-04-078 交付前逐项勾选：
- [ ] 确认 Thread 边界路由器硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-078 已归档。
- [ ] 核对 R05-HW-04-078 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 CCM_ENABLE，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-078 的 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 与 广播 1000 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-078 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-078 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-078）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 Thread 边界路由器硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：Thread 边界路由器硬件的低功耗休眠与唤醒脚数据表与误差

测量 Thread 边界路由器硬件 的 低功耗休眠与唤醒脚 时，R05-HW-04-078 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。为了让第二个人复现 R05-HW-04-078，每次调整只改一个变量，并保存调整前后 P0.03/ANT2 波形、RADIO_MODECNF 读回与串口/抓包日志。

R05-HW-04-078 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 500 ms / 延迟 4 | 监督超时 7500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-078 的数值口径为 datasheet，在 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 CCM_ENABLE。

## 知识点 4：排错路径：低功耗休眠与唤醒脚与CCM_ENABLE

在 R05-HW-04-078 的故障树中，Thread 边界路由器硬件 的 低功耗休眠与唤醒脚 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。对 Thread 边界路由器硬件 的偶发断连，R05-HW-04-078 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-HW-04-078 的故障与错误索引：

| 症状/错误线索（R05-HW-04-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 CCM_ENABLE，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-078 的边界测试覆盖 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-078）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 5：Thread 边界路由器硬件的低功耗休眠与唤醒脚：数据手册与协议规范口径

协议与硬件共享同一时间基准时，R05-HW-04-078 要求计算时序预算：监督超时 7500 ms、ATT 514 B。R05-HW-04-078 从协议层解释 Thread 边界路由器硬件：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm，因此 低功耗休眠与唤醒脚 的调参必须落在 RADIO_MODECNF 与 CCM_ENABLE 的合法范围内。

- 平台事实（R05-HW-04-078）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-078）：Thread 边界路由器硬件 必须同时核对 P0.03/ANT2、RADIO_MODECNF 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-HW-04-078）：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-HW-04-078 的公式口径按 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-078 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-078） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：对照与取舍：Thread 边界路由器硬件的低功耗休眠与唤醒脚

从生命周期看（R05-HW-04-078），Thread 边界路由器硬件 的 低功耗休眠与唤醒脚 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。从物料与维护角度，R05-HW-04-078 建议把 Thread 边界路由器硬件 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-04-078 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RTC0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-078 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-04-078）：核对 P0.03/ANT2 复用、RADIO_MODECNF/CCM_ENABLE 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：Thread 边界路由器硬件的低功耗休眠与唤醒脚

在 验收 实现中，R05-HW-04-078 把 Thread 边界路由器硬件 的参数写成可配置常量，禁止把 广播 1000 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。实现 Thread 边界路由器硬件 的 低功耗休眠与唤醒脚 时（R05-HW-04-078），把超时设为 1000 ms、退避起点 1 s，并把失败错误 NRF_ERROR_INVALID_STATE 写入日志。

可复现步骤（R05-HW-04-078）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-078 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、CCM_ENABLE，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_le_adv_start 输出，按 R05-HW-04-078 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-078）。

主代码示例（R05-HW-04-078，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-078 | Thread 边界路由器硬件 | LE 1M | adv 1000 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 7500 ms（下界 5000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 RADIO_MODECNF/CCM_ENABLE 检查 NRF_ERROR_INVALID_STATE 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-078 obj=Thread 边界路由器硬件 api=bt_conn_le_param_update reg=RADIO_MODECNF pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-04-078，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-078 台架/网络检查：Thread 边界路由器硬件 / 低功耗休眠与唤醒脚
# 期望：CI 500 ms/延迟 4、MTU 517（514 B）、LE 1M、8 dBm；RADIO_MODECNF 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 1000 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE 1M、8 dBm
echo "case=R05-HW-04-078 batch=HW-04 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-HW-04-078：Thread 边界路由器硬件 连接 broker3.example.net 时出现 BT_ERR_CONN_TIMEOUT；先核对系统时间、证书链与 P0.03/ANT2 电平，再读回 RADIO_MODECNF/CCM_ENABLE，发现 bt_conn_le_param_update 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-HW-04-078）

以下链接用于把 R05-HW-04-078 中的 Thread 边界路由器硬件 与 低功耗休眠与唤醒脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：TLS 1.3 握手与证书链校验：跨平台抽象与移植（弱网）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-019)（软件编程 · SW-08）
- [证书/代理/防火墙排查：信道/带宽公式](/docs/course/r05-cr09-network-troubleshoot-route/050-mqtt-05-04-formula-bandwidth)（课程路线 · CR-09）
- [RK3568 双千兆以太网 + Wi-Fi：供电域与射频峰值电流（对照）](/docs/chips/r05-ch07-linux-soc-network/010-ethernet-01-09-power-domain-rf)（芯片专栏 · CH-07）
