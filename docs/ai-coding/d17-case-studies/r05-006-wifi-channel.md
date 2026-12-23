---
title: "Wi-Fi 2.4G/5G 信道中心频率换算主机模型"
description: "主机模型实测案例 wifi-channel：无线/网络 / Wi-Fi 信道；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "wifi-provision", "topic/wifi"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "wifi-channel · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "wifi-channel"
sources:
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "wpa_supplicant.conf 参考 · https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wi-Fi 2.4G/5G 信道中心频率换算主机模型

「Wi-Fi 2.4G/5G 信道中心频率换算主机模型」不假设读者已记住手册细节，因此把对象「wifi-channel 主机模型实验（Wi-Fi STA/AP 配网与断连）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-new-006）。本页按网络调试证据链组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径种子 7762 示例：帧长 90 B、CRC16=0xB8B2、RSSI -47 dBm、退避 4 s、输入约 1082 token/输出约 202 token（示例单价折算 USD 0.000567）。

## 事实与参数锚点：Wi-Fi 2.4G/5G…（D17-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | wifi-channel 主机模型实验（Wi-Fi STA/AP 配网与断连） · 记录 D17-new-006 |
| 主题焦点 | 主机模型实测案例 wifi-channel：无线/网络 / Wi-Fi 信道；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-006 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D17-new-006 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D17-new-006 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-006 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-new-006 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D17-new-006 |

## 协议参数与错误码速查：Wi-Fi 2.4G/5G 信道中心频率换算…（D17-new-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D17-new-006） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7762 示例：帧长 90 B、CRC16=0xB8B2、RSSI -47 dBm、退避 4 s、输入约 1082 token/输出约 202 token（示例单价折算 USD 0.000567） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-new-006 的版本、链接与复查周期 |

## 数据与来源事实（D17-new-006）

- **事实 1：** 实测对象：wifi-channel「Wi-Fi 2.4G/5G 信道中心频率换算主机模型」，领域无线/网络 / Wi-Fi 信道，记录 D17-new-006
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `wifi-channel` 目录运行
- **事实 4：** diff 事实：+11/-1 行（hunks=1），涉及源码/测试共 33 行
- **事实 5：** 测试事实：修复前 3/9（rc=1），修复后 9/9（rc=0），尾行 PASS 9/9
- **事实 6：** 耗时事实：修复前 36.75 ms，修复后 35.96 ms，合计 72.71 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 30 token、输出估算 86 token，折算 USD 0.000112（示例单价口径）
- **事实 8：** 缺陷与修复：首版对所有频段都用 2412+5*(ch-1) 计算，5 GHz 信道 36 会被算成 2587 MHz 这种不可能的频率，且不校验信道范围。修复：2.4 GHz 用 2407+5*ch（ch1–13，ch14=2484）；5 GHz 用 5000+5*ch（ch32–177），校验 band 与信道范围。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-006）
- **事实 10：** 来源与复现：ESP-IDF ESP32-S3 Wi-Fi 文档等 1 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/wifi-channel`，核验日期 2026-12-16（记录 D17-new-006）

## 场景拆解与工程边界：Wi-Fi 2.4G/5G…（D17-new-006）

页面 D17-new-006 面向需要交付结果的读者：核心是 wifi-channel 主机模型实验（Wi-Fi STA/AP 配网与断连） 的网络调试证据链，参数按 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 核对，种子 7762 示例：帧长 90 B、CRC16=0xB8B2、RSSI -47 dBm、退避 4 s、输入约 1082 token/输出约 202 token（示例单价折算 USD 0.000567）。（记录 S7762-3788/1） 事实依据来自 ESP-IDF ESP32-S3 Wi-Fi 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…。（记录 S7762-3788/2）

工作底稿里应保留这一条：认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认）（D17-new-006 / S7762-3788）（补充：见「Wi-Fi 2.4G/5G 信道中心频率换算主机模型」）。对 D17-new-006 而言，典型故障现象：sta 反复 disconnect reason=201/202，这是后续判定与回归的依据（S7762-3788）。对 D17-new-006 而言，典型故障现象：隐藏 SSID/中文 SSID 配网失败，这是后续判定与回归的依据（S7762-3788）。

结合网络调试证据链，日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1；若与预期不符，按 S7762-3788 回到原始证据定位（D17-new-006）。针对网络调试证据链的落地：日志样例：W (3200) wifi:reason 204 handshake timeout；把 D17-new-006 的判定结果写入 S7762-3788。示例值核对行（D17-new-006 / S7762-3788）：90 B、CRC16=0xB8B2、-47 dBm、退避 4 s、token 1082/202、费用 USD 0.000567。

把正常与异常现象都转为可判定条目，并保存到 Wi-Fi STA/AP 配网与断连的证据目录；参数 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…（补充：见「Wi-Fi 2.4G/5G 信道中心频率换算主机模型」）。（记录 S7762-3788/3） 本页 D17-new-006 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S7762-3788/4）

检查 D17-new-006 时不要漏掉：把主机模型实测结果冒充开发板上板实测；把它对应到编号 S7762-3788 的命令输出。在 Wi-Fi STA/AP 配网与断连任务里，示例值/测试计数与服务端记录不一致，随后用 D17-new-006/S7762-3788 的记录对照预期。现场核对项（D17-new-006）：修复后目标测试全部通过且输出尾行为 PASS n/n，同时保留 S7762-3788 的原始输出。本页 D17-new-006 的种子算例（S7762-3788）：帧长 90 B、CRC16=0xB8B2、RSSI -47 dBm、退避 4 s、输入约 1082 token/输出约 202 token（USD 0.000567）。

面向 Wi-Fi STA/AP 配网与断连的「Wi-Fi 2.4G/5G 信道中心频率换算主机模型」（D17-new-006）：先列网络调试证据链的输入/输出与判定阈值，再运行 `python3 test_impl.py` 对照结果。（记录 S7762-3788/5） 记录 D17-new-006/S7762-3788 的示例参数：90 B 帧、0xB8B2 校验、-47 dBm、4 s 退避、1082/202 token（USD 0.000567）。完成后把本页 D17-new-006 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S7762-3788/6）

现场核对项（D17-new-006）：耗时/token 估算口径与页内字段一致，同时保留 S7762-3788 的原始输出。结合网络调试证据链，在最小实现上应用修复并复查 diff；若与预期不符，按 S7762-3788 回到原始证据定位（D17-new-006）。把以下内容写入 D17-new-006 的复现记录：实测对象：wifi-channel「Wi-Fi 2.4G/5G 信道中心频率换算主机模型」，领域无线/网络 / Wi-Fi 信道，记录 D17-new-006（S7762-3788）。

## 方法要点（8 条）（D17-new-006）

1. **范围与完成定义。** 处理「Wi-Fi 2.4G/5G 信道中心频率换算主机模型」时先固定完成定义：以 `python3 test_impl.py` 复跑并满足「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，改动范围限定在 wifi-channel 主机模型实验（Wi-Fi STA/AP 配网与断连），不顺手修改无关模块。记录 D17-new-006：对象 wifi-channel 主机模型实验（Wi-Fi STA/AP 配网与断连），方法网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF ESP32-S3 Wi-Fi 文档，噪声日志先裁剪并保留行号。本页输入标识 wifi-channel，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算种子 7762 示例：帧长 90 B、CRC16=0xB8B2、RSSI -47 dBm、退避 4 s、输入约 1082 token/输出约 202 token（示例单价折算 USD 0.000567）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 7762 示例：帧长 90 B、CRC16=0xB8B2、RSSI -47 dBm、退避 4 s、输入约 1082 token/输出约 202 token（示例单价折算 USD 0.000567） 仅用于说明计算口径。核验口径 D17-new-006：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 test_impl.py` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D17-new-006：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D17-new-006）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D17-new-006）：首版对所有频段都用 2412+5*(ch-1) 计算，5 GHz 信道 36 会被算成 2587 MHz…；次级风险把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 7762 示例：帧长 90 B、CRC16=0xB8B2、RSSI -47 dBm、退避 4 s、输入约 1082 token/输出约 202 token（示例单价折算 USD 0.000567） 记录。边界记录（D17-new-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 test_impl.py` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D17-new-006）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-new-006）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | Wi-Fi 2.4G/5G 信道中心频率换算主机模型；领域无线/网络 / Wi-Fi 信道；记录 D17-new-006 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 11 行、删除 1 行（hunks=1）；涉及源码/测试合计 33 行 |
| 测试结果 | 修复前 3/9 通过（rc=1）；修复后 9/9 通过（rc=0）；尾行 `PASS 9/9` |
| 耗时（墙钟） | 修复前 36.75 ms；修复后 35.96 ms；合计 72.71 ms（本机实测） |
| Token/费用口径 | 输入估算 30 token、输出估算 86 token，按示例单价折算 USD 0.000112；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。|
| 失败与修复过程 | 失败：首版对所有频段都用 2412+5*(ch-1) 计算，5 GHz 信道 36 会被算成 2587 MHz 这种不可能的频率，且不校验信道范围。修复：2.4 GHz 用 2407+5*ch（ch1–13，ch14=2484）；5 GHz 用 5000+5*ch（ch32–177），校验 band 与信道范围。|
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-new-006） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/wifi-channel`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-new-006）

```text
PASS 3/9
```

### 修复后输出尾行（D17-new-006）

```text
PASS 9/9
```

### 关键代码与 diff 摘要（D17-new-006）

```diff
--- before

+++ after

@@ -1,2 +1,12 @@

 def run(band, ch):
-    return 2412 + 5 * (ch - 1)
+    if band == "2.4":
+        if ch == 14:
+            return 2484
+        if ch < 1 or ch > 13:
+            raise ValueError("2.4GHz channel")
+        return 2407 + 5 * ch
+    if band == "5":
+        if ch < 32 or ch > 177:
+            raise ValueError("5GHz channel")
+        return 5000 + 5 * ch
+    raise ValueError("band")
```

## 常见误区（D17-new-006）

- **误区 1：** 把「首版对所有频段都用 2412+5*(ch-1) 计算，5 GHz 信道 36 会被算成 2587 MHz…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-new-006）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-006）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节需与 Wi-Fi STA/AP 配网与断连匹配（D17-new-006）。纠正：只保留成功日志而丢失失败与修复证据（记录 D17-new-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-new-006）。纠正：示例值/测试计数与服务端记录不一致（记录 D17-new-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7762 示例：帧长 90 B、CRC16=0xB8B2、RSSI -47 dBm、退避 4 s、输入约 1082 token/输出约 202 token（示例单价折算 USD 0.000567） 仅作口径说明，上板需仪器与环境记录（D17-new-006）。纠正：首版对所有频段都用 2412+5*(ch-1) 计算，5 GHz 信道 36 会被算成 2587 MHz 这种不可能的频率…（记录 D17-new-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-new-006）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-006）。

## 验收检查清单（D17-new-006）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-new-006）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-new-006）
- [ ] diff 仅包含必要改动且可逐行解释（D17-new-006）
- [ ] 耗时/token 估算口径与页内字段一致（D17-new-006）
- [ ] 明确标注 host-model 非开发板实测（D17-new-006）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-new-006）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-new-006）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档的适用版本/章节并标注来源（D17-new-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-new-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-new-006）

## 关联阅读（D17-new-006）

- 配套深化页：[r05-deepen-006-wifi-channel-plan.md](r05-deepen-006-wifi-channel-plan.md)
- 同模块关联：[r05-002-coap-option.md](r05-002-coap-option.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 来源与访问日期（D17-new-006）

以下来源用于「Wi-Fi 2.4G/5G 信道中心频率换算主机模型」 口径核对（记录 D17-new-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-006）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-006）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-006）

---

**上一篇**：[IPv4 首部 Internet 校验和主机模型](./r05-005-ipv4-checksum.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LoRa 空中时间（Time on Air）计算主机模型](./r05-007-lora-airtime.md)
