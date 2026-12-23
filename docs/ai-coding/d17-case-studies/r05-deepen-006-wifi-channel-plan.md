---
title: "2.4GHz Wi-Fi 信道重叠评分主机模型"
description: "主机模型深化实测 wifi-channel-plan：无线/网络 / Wi-Fi 信道规划；边界与错误注入用例、复现步骤、差异与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r05-006-wifi-channel.md"
case_env: "wifi-channel-plan · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "wifi-channel-plan"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 2.4GHz Wi-Fi 信道重叠评分主机模型

「2.4GHz Wi-Fi 信道重叠评分主机模型」不假设读者已记住手册细节，因此把对象「wifi-channel-plan 主机模型实验（Wi-Fi STA/AP 配网与断连）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-deepen-006）。本页按网络调试证据链组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径种子 7775 示例：帧长 103 B、CRC16=0xE6AF、RSSI -60 dBm、退避 1 s、输入约 1095 token/输出约 215 token（示例单价折算 USD 0.000586）。

## 工程锚点表：2.4GHz Wi-Fi 信道重叠评分主…（D17-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | wifi-channel-plan 主机模型实验（Wi-Fi STA/AP 配网与断连） · 记录 D17-deepen-006 |
| 主题焦点 | 主机模型深化实测 wifi-channel-plan：无线/网络 / Wi-Fi 信道规划；边界与错误注入用例、复现步骤、差异与费用口径（非开发板实测） · 记录 D17-deepen-006 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D17-deepen-006 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D17-deepen-006 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-006 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-deepen-006 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D17-deepen-006 |

## 参数、时序与日志速查：2.4GHz Wi-Fi 信道重叠评分主机模…（D17-deepen-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D17-deepen-006） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7775 示例：帧长 103 B、CRC16=0xE6AF、RSSI -60 dBm、退避 1 s、输入约 1095 token/输出约 215 token（示例单价折算 USD 0.000586） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-deepen-006 的版本、链接与复查周期 |

## 核验事实列表（D17-deepen-006）

- **事实 1：** 实测对象：wifi-channel-plan「2.4GHz Wi-Fi 信道重叠评分主机模型」，领域无线/网络 / Wi-Fi 信道规划，记录 D17-deepen-006
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `wifi-channel-plan` 目录运行
- **事实 4：** diff 事实：+5/-1 行（hunks=1），涉及源码/测试共 27 行
- **事实 5：** 测试事实：修复前 3/9（rc=1），修复后 9/9（rc=0），尾行 PASS 9/9
- **事实 6：** 耗时事实：修复前 41.58 ms，修复后 41.39 ms，合计 82.97 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 31 token、输出估算 47 token，折算 USD 6.6e-05（示例单价口径）
- **事实 8：** 缺陷与修复：首版用 100-25*d 连续扣分且 d=4 还没归零，与 DSSS/CCK 20 MHz 频谱掩模下「相距 5 个信道以上不重叠」的工程口径不符。修复：信道 1–13 合法；同信道 100，间隔 1/2/3/4 分别 80/60/40/20，间隔 ≥5 计 0；越界抛 ValueError。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-deepen-006）
- **事实 10：** 来源与复现：ESP-IDF ESP32-S3 Wi-Fi 文档等 1 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/wifi-channel-plan`，核验日期 2026-12-16（记录 D17-deepen-006）

## 工程场景与边界条件：2.4GHz Wi-Fi 信道重叠评分主…（D17-deepen-006）

「2.4GHz Wi-Fi 信道重叠评分主机模型」（D17-deepen-006）不假设读者记住手册细节，先把 wifi-channel-plan 主机模型实验（Wi-Fi STA/AP 配网与断连） 的寄存器/协议字段与网络调试证据链的观测点放到同一证据目录。（记录 S7775-7796/1） 风险前置检查：首版用 100-25*d 连续扣分且 d=4 还没归零，与 DSSS/CCK 20 MHz 频谱掩模下「相距 5…；同时避免把主机模型实测结果冒充开发板上板实测。两项都要写成失败注入或回归用例（补充：见「2.4GHz Wi-Fi 信道重叠评分主机模型」）。（记录 S7775-7796/2）

把以下内容写入 D17-deepen-006 的复现记录：修复后目标测试全部通过且输出尾行为 PASS n/n（S7775-7796）。把以下内容写入 D17-deepen-006 的复现记录：耗时/token 估算口径与页内字段一致（S7775-7796）。具体到 D17-deepen-006：在最小实现上应用修复并复查 diff。

针对网络调试证据链的落地：运行测试脚本确认由失败转全部通过；把 D17-deepen-006 的判定结果写入 S7775-7796。结合 Wi-Fi STA/AP 配网与断连的现场条件，环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017；在 D17-deepen-006 中以 `python3 test_impl.py` 复验并登记 S7775-7796。编号 S7775-7796（D17-deepen-006）的算例条件：CRC16=0xE6AF，帧长 103 B，信号 -60 dBm，重试退避 1 s，预算 1095+215 token（USD 0.000586）。

每条结论都对应 ESP-IDF ESP32-S3 Wi-Fi 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D17-deepen-006）（补充：见「2.4GHz Wi-Fi 信道重叠评分主机模型」）。（记录 S7775-7796/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S7775-7796/4）

本页证据要求写明：diff 事实：+5/-1 行（hunks=1），涉及源码/测试共 27 行，并据此记录 S7775-7796。从 Wi-Fi STA/AP 配网与断连的观测点出发，耗时事实：修复前 41.58 ms，修复后 41.39 ms，合计 82.97 ms（本机墙钟）；D17-deepen-006 的复跑结果记入 S7775-7796。具体到 D17-deepen-006：缺陷与修复：首版用 100-25*d 连续扣分且 d=4 还没归零，与 DSSS/CCK 20 MHz 频谱掩模下「相距 5 个信道以上不重叠」的工程口径不符。修复：信道 1–13 合法；同信道 100，间隔 1/2/3/4 分别 80/60/40/20，间隔 ≥5 计 0；越界抛 ValueError。本页 S7775-7796 复算样例：0xE6AF（CRC16）、103 B 载荷、-60 dBm、1 s、1095/215 token、USD 0.000586，记录于 D17-deepen-006。

D17-deepen-006 把「2.4GHz Wi-Fi 信道重叠评分主机模型」当作可验证工程：对象 wifi-channel-plan 主机模型实验（Wi-Fi STA/AP 配网与断连），方法网络调试证据链，预算口径种子 7775 示例：帧长 103 B、CRC16=0xE6AF、RSSI -60 dBm、退避 1 s、输入约 1095 token/输出约 215 token（示例单价折算 USD 0.000586）。（记录 S7775-7796/5） 对 D17-deepen-006 的预算口径（S7775-7796）：输入 1095 token、输出 215 token、折算 USD 0.000586；伴随 0xE6AF/103 B/-60 dBm/1 s 的复算参数。验收以「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「2.4GHz Wi-Fi 信道重叠评分主机模型」）。（记录 S7775-7796/6）

对 D17-deepen-006 的验收而言，来源与复现：ESP-IDF ESP32-S3 Wi-Fi 文档等 1 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/wifi-channel-plan`，核验日期 2026-12-16（记录 D17-deepen-006）；核对通过后登记 S7775-7796。结合网络调试证据链，ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15 4WAY_HANDSHAKE_TIMEOUT；esp_wifi_set_ps/set_storage；若与预期不符，按 S7775-7796 回到原始证据定位（D17-deepen-006）。复核 D17-deepen-006 时逐字确认：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器（S7775-7796）。

## 落地步骤要点（8 条）（D17-deepen-006）

1. **范围与完成定义。** 处理「2.4GHz Wi-Fi 信道重叠评分主机模型」时先固定完成定义：以 `python3 test_impl.py` 复跑并满足「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，改动范围限定在 wifi-channel-plan 主机模型实验（Wi-Fi STA/AP 配网与断连），不顺手修改无关模块。记录 D17-deepen-006：对象 wifi-channel-plan 主机模型实验（Wi-Fi STA/AP 配网与断连），方法网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF ESP32-S3 Wi-Fi 文档，噪声日志先裁剪并保留行号。本页输入标识 wifi-channel-plan，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 7775 示例：帧长 103 B、CRC16=0xE6AF、RSSI -60 dBm、退避 1 s、输入约 1095 token/输出约 215 token（示例单价折算 USD 0.000586）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 7775 示例：帧长 103 B、CRC16=0xE6AF、RSSI -60 dBm、退避 1 s、输入约 1095 token/输出约 215 token（示例单价折算 USD 0.000586） 仅用于说明计算口径。核验口径 D17-deepen-006：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 test_impl.py` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D17-deepen-006：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖修复前测试确实失败（rc≠0）且原因与缺陷描述一致与异常路径；保留 `python3 test_impl.py` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D17-deepen-006）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：首版用 100-25*d 连续扣分且 d=4 还没归零，与 DSSS/CCK 20 MHz 频谱掩模下「相距 5…；次级风险：把主机模型实测结果冒充开发板上板实测。两者都应写成反例/失败注入并加入回归集。反例记录（D17-deepen-006）：首版用 100-25*d 连续扣分且 d=4 还没归零，与 DSSS/CCK 20 MHz 频谱掩模下「相距 5…；次级风险把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D17-deepen-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 test_impl.py` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D17-deepen-006）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-deepen-006）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | 2.4GHz Wi-Fi 信道重叠评分主机模型；领域无线/网络 / Wi-Fi 信道规划；记录 D17-deepen-006 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 5 行、删除 1 行（hunks=1）；涉及源码/测试合计 27 行 |
| 测试结果 | 修复前 3/9 通过（rc=1）；修复后 9/9 通过（rc=0）；尾行 `PASS 9/9` |
| 耗时（墙钟） | 修复前 41.58 ms；修复后 41.39 ms；合计 82.97 ms（本机实测） |
| Token/费用口径 | 输入估算 31 token、输出估算 47 token，按示例单价折算 USD 6.6e-05；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。|
| 失败与修复过程 | 失败：首版用 100-25*d 连续扣分且 d=4 还没归零，与 DSSS/CCK 20 MHz 频谱掩模下「相距 5 个信道以上不重叠」的工程口径不符。修复：信道 1–13 合法；同信道 100，间隔 1/2/3/4 分别 80/60/40/20，间隔 ≥5 计 0；越界抛 ValueError。|
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-deepen-006） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/wifi-channel-plan`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-deepen-006）

```text
PASS 3/9
```

### 修复后输出尾行（D17-deepen-006）

```text
PASS 9/9
```

### 关键代码与 diff 摘要（D17-deepen-006）

```diff
--- before

+++ after

@@ -1,2 +1,6 @@

 def run(a, b):
-    return max(0, 100 - 25 * abs(a - b))
+    if a < 1 or a > 13 or b < 1 or b > 13:
+        raise ValueError("channel")
+    d = abs(a - b)
+    table = {0: 100, 1: 80, 2: 60, 3: 40, 4: 20}
+    return table.get(d, 0)
```

## 失败样例与纠正（D17-deepen-006）

- **误区 1：** 把「首版用 100-25*d 连续扣分且 d=4 还没归零，与 DSSS/CCK 20 MHz…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-deepen-006）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-deepen-006）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D17-deepen-006）。纠正：只保留成功日志而丢失失败与修复证据（记录 D17-deepen-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-deepen-006）。纠正：示例值/测试计数与服务端记录不一致（记录 D17-deepen-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7775 示例：帧长 103 B、CRC16=0xE6AF、RSSI -60 dBm、退避 1 s、输入约 1095 token/输出约 215 token（示例单价折算 USD 0.000586） 仅作口径说明，上板需仪器与环境记录（D17-deepen-006）。纠正：首版用 100-25*d 连续扣分且 d=4 还没归零，与 DSSS/CCK 20 MHz 频谱掩模下「相距 5…（记录 D17-deepen-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-deepen-006）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-deepen-006）。

## 验收核对表（D17-deepen-006）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-deepen-006）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-deepen-006）
- [ ] diff 仅包含必要改动且可逐行解释（D17-deepen-006）
- [ ] 耗时/token 估算口径与页内字段一致（D17-deepen-006）
- [ ] 明确标注 host-model 非开发板实测（D17-deepen-006）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-deepen-006）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-deepen-006）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D17-deepen-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-deepen-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-deepen-006）

## 相关条目（D17-deepen-006）

- 基础页：[r05-006-wifi-channel.md](r05-006-wifi-channel.md)
- 同模块关联：[r05-deepen-002-coap-message-parse.md](r05-deepen-002-coap-message-parse.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 来源与访问日期（D17-deepen-006）

以下来源用于「2.4GHz Wi-Fi 信道重叠评分主机模型」 口径核对（记录 D17-deepen-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-006）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-006）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-006）

---

**上一篇**：[UDP 伪首部校验和主机模型](./r05-deepen-005-udp-checksum.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LoRaWAN 占空比最小发送间隔主机模型](./r05-deepen-007-lora-dutycycle.md)
