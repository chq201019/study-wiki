---
title: "NFC NDEF URI 前缀压缩编码主机模型"
description: "主机模型实测案例 ndef-uri：近场通信 / NDEF 编码；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "gnss-nfc", "topic/gnss", "topic/nfc"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "ndef-uri · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: "ndef-uri"
sources:
  - "Android NFC NDEF 开发文档 · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Android NFC NDEF 开发文档（NTAG 参考） · https://developer.android.com/develop/connectivity/nfc/nfc · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NMEA 0183 标准说明 · https://www.nmea.org/nmea-0183.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# NFC NDEF URI 前缀压缩编码主机模型

「NFC NDEF URI 前缀压缩编码主机模型」不假设读者已记住手册细节，因此把对象「ndef-uri 主机模型实验（GNSS/NFC/ESP-NOW 外设联调）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D17-new-009）。本页按网络调试证据链组织：验收命令为 `python3 test_impl.py`，通过标准为「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，核验日期 2026-12-16；算例口径种子 8053 示例：帧长 21 B、CRC16=0x0CE5、RSSI -63 dBm、退避 8 s、输入约 1373 token/输出约 493 token（示例单价折算 USD 0.001004）。

## 输入与约束锚点：NFC NDEF URI 前缀压缩编码主…（D17-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ndef-uri 主机模型实验（GNSS/NFC/ESP-NOW 外设联调） · 记录 D17-new-009 |
| 主题焦点 | 主机模型实测案例 ndef-uri：近场通信 / NDEF 编码；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-009 |
| 关键参数/锚点 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV… · 记录 D17-new-009 |
| 寄存器/环境/约束 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… · 记录 D17-new-009 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-009 |
| 验收指标 | 修复前测试确实失败（rc≠0）且原因与缺陷描述一致 · 记录 D17-new-009 |
| 适用版本/核验日期 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 +…；核验日期：2026-12-16 · 记录 D17-new-009 |

## 协议字段与现象速查：NFC NDEF URI 前缀压缩编码主机模…（D17-new-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 + GNSS 模组（UART）+ PN532/ST25R NFC（I2C/SPI）+ ESP-NOW 节点 / STM32G4 + NEO-M8N + NTAG213 | 页面对象 GNSS/NFC/ESP-NOW（D17-new-009） |
| 关键参数与范围 | GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI type 'U'=0x55，前缀码 0x01–0x06… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | GNSS TX/RX、PPS、天线馈电 3.3 V；NFC 线圈 13.56 MHz 匹配电容、I2C SDA/SCL 上拉 4.7 kΩ；ESP-NOW 天线同 Wi-Fi 2.4 GHz 信道 | 按板级设计与数据手册检查 |
| 常用命令 | python3 -m serial.tools.miniterm /dev/ttyUSB0 9600 ; python3 nmea_checksum.py --port /dev/ttyUSB0 ; i2cdetect -y 1 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | ＄GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ; ＄GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A ; E (900) nmea: checksum mismatch… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | GNSS 天线室外 + u-center/串口监视 + NFC 手机/卡片 + 逻辑分析仪 I2C + 第二块 ESP32 做 ESP-NOW 对端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8053 示例：帧长 21 B、CRC16=0x0CE5、RSSI -63 dBm、退避 8 s、输入约 1373 token/输出约 493 token（示例单价折算 USD 0.001004） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | nmea；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D17-new-009 的版本、链接与复查周期 |

## 可核验事实清单（D17-new-009）

- **事实 1：** 实测对象：ndef-uri「NFC NDEF URI 前缀压缩编码主机模型」，领域近场通信 / NDEF 编码，记录 D17-new-009
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `ndef-uri` 目录运行
- **事实 4：** diff 事实：+5/-2 行（hunks=1），涉及源码/测试共 30 行
- **事实 5：** 测试事实：修复前 4/8（rc=1），修复后 8/8（rc=0），尾行 PASS 8/8
- **事实 6：** 耗时事实：修复前 42.72 ms，修复后 51.4 ms，合计 94.12 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 84 token、输出估算 109 token，折算 USD 0.000156（示例单价口径）
- **事实 8：** 缺陷与修复：首版按 http: / → http://www. 的顺序匹配，且未包含 https: / 前缀，导致 https://www.example.com 被错误编码为 0x04 + www.example.com。修复：按 NFC Forum 前缀码表按最长前缀优先匹配：https://www.=0x02、http://www.=0x01、https://=0x04、http://=0x03、tel:=0x05、mailto:=0x06，否则 0x00+完整 URI。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-009）
- **事实 10：** 来源与复现：Android NFC NDEF 开发文档等 2 项官方来源；实验目录 `/tmp/opencode/ai_r05_cases/ndef-uri`，核验日期 2026-12-16（记录 D17-new-009）

## 适用场景与风险边界：NFC NDEF URI 前缀压缩编码主…（D17-new-009）

本页 D17-new-009 处理「NFC NDEF URI 前缀压缩编码主机模型」，对象锁定为 ndef-uri 主机模型实验（GNSS/NFC/ESP-NOW 外设联调），方法以网络调试证据链为主线，先固定种子 8053 示例：帧长 21 B、CRC16=0x0CE5、RSSI -63 dBm、退避 8 s、输入约 1373 token/输出约 493 token（示例单价折算 USD 0.001004）。（记录 S8053-3994/1） 如果 Android NFC NDEF 开发文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S8053-3994/2）

围绕 D17-new-009，修复前测试确实失败（rc≠0）且原因与缺陷描述一致；该条对应记录编号 S8053-3994。本页证据要求写明：diff 仅包含必要改动且可逐行解释，并据此记录 S8053-3994。将保存修复前失败输出与基线耗时列为 D17-new-009 的必填证据（编号 S8053-3994）。

面向 GNSS/NFC/ESP-NOW 外设联调，在最小实现上应用修复并复查 diff；若偏差超阈值，按 D17-new-009 的步骤回退（S8053-3994）。在执行记录中补充：实测对象：ndef-uri「NFC NDEF URI 前缀压缩编码主机模型」，领域近场通信 / NDEF 编码，记录 D17-new-009，并由 D17-new-009 的验收清单核对（S8053-3994）。示例值核对行（D17-new-009 / S8053-3994）：21 B、CRC16=0x0CE5、-63 dBm、退避 8 s、token 1373/493、费用 USD 0.001004（补充：见「NFC NDEF URI 前缀压缩编码主机模型」）。

执行顺序采用单变量：先记录基线 `python3 test_impl.py`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「NFC NDEF URI 前缀压缩编码主机模型」）。（记录 S8053-3994/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D17-new-009 记录不得只留结论。（记录 S8053-3994/4）

工作底稿里应保留这一条：命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `ndef-uri` 目录运行（D17-new-009 / S8053-3994）。从风险控制角度，测试事实：修复前 4/8（rc=1），修复后 8/8（rc=0），尾行 PASS 8/8；在 D17-new-009 中把它写成失败注入或回归用例（S8053-3994）。复核 D17-new-009 时逐字确认：费用口径：输入估算 84 token、输出估算 109 token，折算 USD 0.000156（示例单价口径）（S8053-3994）。示例值核对行（D17-new-009 / S8053-3994）：21 B、CRC16=0x0CE5、-63 dBm、退避 8 s、token 1373/493、费用 USD 0.001004（补充：见「NFC NDEF URI 前缀压缩编码主机模型」）。

把「NFC NDEF URI 前缀压缩编码主机模型」当作一次可复跑的小工程（D17-new-009）：对象 ndef-uri 主机模型实验（GNSS/NFC/ESP-NOW 外设联调），关键约束 GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…，并用网络调试证据链固定变量。（记录 S8053-3994/5） 对 D17-new-009 的预算口径（S8053-3994）：输入 1373 token、输出 493 token、折算 USD 0.001004；伴随 0x0CE5/21 B/-63 dBm/8 s 的复算参数。本页 D17-new-009 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S8053-3994/6）

对 D17-new-009 而言，验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（记录 D17-new-009），这是后续判定与回归的依据（S8053-3994）。从 GNSS/NFC/ESP-NOW 外设联调的观测点出发，GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV 0x03、短长度/0xFF 长长度；ESP-NOW 2.4 GHz 250 字节载荷、同信道；D17-new-009 的复跑结果记入 S8053-3994。具体到 D17-new-009：GNSS 冷启动 30–120 s、热启动 1–10 s、1 PPS；NFC 轮询 100–300 ms、读卡距离 <4 cm；ESP-NOW 发送回调 1–10 ms、无连接重试由应用实现。

## 操作要点（8 条）（D17-new-009）

1. **范围与完成定义。** 处理「NFC NDEF URI 前缀压缩编码主机模型」时先固定完成定义：以 `python3 test_impl.py` 复跑并满足「修复前测试确实失败（rc≠0）且原因与缺陷描述一致」，改动范围限定在 ndef-uri 主机模型实验（GNSS/NFC/ESP-NOW 外设联调），不顺手修改无关模块。记录 D17-new-009：对象 ndef-uri 主机模型实验（GNSS/NFC/ESP-NOW 外设联调），方法网络调试证据链，验收命令 `python3 test_impl.py`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Android NFC NDEF 开发文档，噪声日志先裁剪并保留行号。本页输入标识 ndef-uri，来源锚点 Android NFC NDEF 开发文档，算例/预算种子 8053 示例：帧长 21 B、CRC16=0x0CE5、RSSI -63 dBm、退避 8 s、输入约 1373 token/输出约 493 token（示例单价折算 USD 0.001004）。
3. **事实参数与口径。** 引用官方来源 Android NFC NDEF 开发文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D17-new-009：GNSS UART 9600/115200 8N1、NMEA 0183 句以 ＄ 开头 * 后 2 位 XOR 校验、GGA/RMC 1 Hz；NFC 13.56 MHz ISO 14443-A、NDEF TLV…；寄存器/字段 NMEA GGA 字段：UTC、纬度 ddmm.mmmm、N/S、经度 dddmm.mmmm、E/W、定位质量 0/1/2/4、卫星数、HDOP、海拔；NDEF 记录头 MB/ME/CF/SR/IL/TNF(0x01 well-known)，RTD URI…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D17-new-009：先执行 `python3 test_impl.py` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖修复前测试确实失败（rc≠0）且原因与缺陷描述一致与异常路径；保留 `python3 test_impl.py` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D17-new-009）：修复前测试确实失败（rc≠0）且原因与缺陷描述一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D17-new-009）：首版按 http: / → http://www. 的顺序匹配，且未包含 https: / 前缀，导致 https:…；次级风险把主机模型实测结果冒充开发板上板实测。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 8053 示例：帧长 21 B、CRC16=0x0CE5、RSSI -63 dBm、退避 8 s、输入约 1373 token/输出约 493 token（示例单价折算 USD 0.001004） 记录。边界记录（D17-new-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D17-new-009）：下次重跑 `python3 test_impl.py`，更新来源日期与遗留项清单。

## 实测记录与可复现数据（D17-new-009）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | NFC NDEF URI 前缀压缩编码主机模型；领域近场通信 / NDEF 编码；记录 D17-new-009 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017 |
| 完整命令 | `python3 test_impl.py` |
| 关键 diff 与改动行数 | 新增 5 行、删除 2 行（hunks=1）；涉及源码/测试合计 30 行 |
| 测试结果 | 修复前 4/8 通过（rc=1）；修复后 8/8 通过（rc=0）；尾行 `PASS 8/8` |
| 耗时（墙钟） | 修复前 42.72 ms；修复后 51.4 ms；合计 94.12 ms（本机实测） |
| Token/费用口径 | 输入估算 84 token、输出估算 109 token，按示例单价折算 USD 0.000156；输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。|
| 失败与修复过程 | 失败：首版按 http: / → http://www. 的顺序匹配，且未包含 https: / 前缀，导致 https://www.example.com 被错误编码为 0x04 + www.example.com。修复：按 NFC Forum 前缀码表按最长前缀优先匹配：https://www.=0x02、http://www.=0x01、https://=0x04、http://=0x03、tel:=0x05、mailto:=0x06，否则 0x00+完整 URI。|
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：只证明主机侧协议/算法逻辑复现与修复，不代表上板波形或寄存器读回（D17-new-009） |
| 可复现步骤 | 进入 `/tmp/opencode/ai_r05_cases/ndef-uri`，运行 `python3 test_impl.py`，对比修复前后 PASS 计数、diff 与耗时 |

### 修复前输出尾行（D17-new-009）

```text
PASS 4/8
```

### 修复后输出尾行（D17-new-009）

```text
PASS 8/8
```

### 关键代码与 diff 摘要（D17-new-009）

```diff
--- before

+++ after

@@ -1,4 +1,7 @@

 def run(uri):
-    table = [("http://", 0x03), ("http://www.", 0x01), ("tel:", 0x05), ("mailto:", 0x06)]
-    for p, code in table:
+    if not isinstance(uri, str) or not uri:
+        raise ValueError("uri")
+    table = [("https://www.", 0x02), ("http://www.", 0x01), ("https://", 0x04),
+             ("http://", 0x03), ("tel:", 0x05), ("mailto:", 0x06)]
+    for p, code in sorted(table, key=lambda x: -len(x[0])):
         if uri.startswith(p):
```

## 失败样例与纠正（D17-new-009）

- **误区 1：** 把「首版按 http: / → http://www. 的顺序匹配，且未包含 https: / 前缀，导致…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D17-new-009）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-009）。
- **误区 2：** 未核对版本与来源就引用参数：Android NFC NDEF 开发文档的适用版本/章节需与 GNSS/NFC/ESP-NOW 外设联调匹配（D17-new-009）。纠正：只保留成功日志而丢失失败与修复证据（记录 D17-new-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把主机模型实测结果冒充开发板上板实测，必须保留失败输出与 diff（D17-new-009）。纠正：示例值/测试计数与服务端记录不一致（记录 D17-new-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8053 示例：帧长 21 B、CRC16=0x0CE5、RSSI -63 dBm、退避 8 s、输入约 1373 token/输出约 493 token（示例单价折算 USD 0.001004） 仅作口径说明，上板需仪器与环境记录（D17-new-009）。纠正：首版按 http: / → http://www. 的顺序匹配，且未包含 https: / 前缀，导致 https:/…（记录 D17-new-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D17-new-009）。纠正：把主机模型实测结果冒充开发板上板实测（记录 D17-new-009）。

## 核对清单（D17-new-009）

- [ ] 修复前测试确实失败（rc≠0）且原因与缺陷描述一致（D17-new-009）
- [ ] 修复后目标测试全部通过且输出尾行为 PASS n/n（D17-new-009）
- [ ] diff 仅包含必要改动且可逐行解释（D17-new-009）
- [ ] 耗时/token 估算口径与页内字段一致（D17-new-009）
- [ ] 明确标注 host-model 非开发板实测（D17-new-009）
- [ ] 命令可在同一目录复跑并复现相同结果（D17-new-009）
- [ ] 已保存 `python3 test_impl.py` 的原始输出、退出码与版本/日期（2026-12-16）（D17-new-009）
- [ ] 已核对 Android NFC NDEF 开发文档的适用版本/章节并标注来源（D17-new-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D17-new-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D17-new-009）

## 参考与互链（D17-new-009）

- 配套深化页：[r05-deepen-009-ndef-tlv.md](r05-deepen-009-ndef-tlv.md)
- 同模块关联：[r05-012-at-response.md](r05-012-at-response.md)
- 跨模块阅读 D20：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 跨模块入口（D02）：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)

## 来源与口径核对（D17-new-009）

以下来源用于「NFC NDEF URI 前缀压缩编码主机模型」 口径核对（记录 D17-new-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Android NFC NDEF 开发文档：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-009）
- Android NFC NDEF 开发文档（NTAG 参考）：[https://developer.android.com/develop/connectivity/nfc/nfc](https://developer.android.com/develop/connectivity/nfc/nfc)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-009）
- NMEA 0183 标准说明：[https://www.nmea.org/nmea-0183.html](https://www.nmea.org/nmea-0183.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-009）

---

**上一篇**：[NMEA 0183 校验和核对主机模型](./r05-008-nmea-checksum.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MAC 地址合法性/组播/本地管理位分类主机模型](./r05-010-mac-classify.md)
