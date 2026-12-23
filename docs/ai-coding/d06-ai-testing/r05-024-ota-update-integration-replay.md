---
title: "从用例到证据：OTA 升级集成测试与抓包回放"
description: "无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate）的集成测试与抓包回放：测试边界…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 从用例到证据：OTA 升级集成测试与抓包回放

「从用例到证据：OTA 升级集成测试与抓包回放」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-new-024）。本页按集成测试与抓包回放组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚（补充：见「从用例到证据：OTA 升级集成测试与抓包回放」）。」，核验日期 2026-12-16；算例口径种子 8382 示例：帧长 110 B、CRC16=0x715E、RSSI -62 dBm、退避 4 s、输入约 1702 token/输出约 342 token（示例单价折算 USD 0.000921）。

## 场景锚点与输入事实：从用例到证据：OTA 升级…（D06-new-024）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D06-new-024 |
| 主题焦点 | 无线 OTA 升级、签名与回滚（ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC… · 记录 D06-new-024 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D06-new-024 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D06-new-024 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D06-new-024 |
| 验收指标 | 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。· 记录 D06-new-024 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D06-new-024 |

## 协议字段与现象速查：从用例到证据：OTA 升级集成测试与抓包回…（D06-new-024）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D06-new-024） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8382 示例：帧长 110 B、CRC16=0x715E、RSSI -62 dBm、退避 4 s、输入约 1702 token/输出约 342 token（示例单价折算 USD 0.000921） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-new-024 的版本、链接与复查周期 |

## 本页事实清单（D06-new-024）

- **事实 1：** 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。（D06-new-024）
- **事实 2：** 抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。（D06-new-024）
- **事实 3：** 集成环境用容器跑 Mosquitto/CoAP 服务器与 tc netem 弱网，减少对真实 AP/broker 的依赖。（D06-new-024）
- **事实 4：** 断言不仅看最终结果，还检查抓包字段：MQTT 报文类型、ACK 匹配、TLS SNI、TCP 重传次数。（D06-new-024）
- **事实 5：** 每个集成用例记录环境版本（broker/openssl/SDK）与随机种子，保证可重复。（D06-new-024）
- **事实 6：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D06-new-024）
- **事实 7：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D06-new-024）
- **事实 8：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D06-new-024）
- **事实 9：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D06-new-024）
- **事实 10：** 种子 8382 示例：帧长 110 B、CRC16=0x715E、RSSI -62 dBm、退避 4 s、输入约 1702 token/输出约 342 token（示例单价折算 USD 0.000921）（D06-new-024）

## 场景说明与限制条件：从用例到证据：OTA 升级…（D06-new-024）

「从用例到证据：OTA 升级集成测试与抓包回放」（D06-new-024）不假设读者记住手册细节，先把无线 OTA 升级、签名与回滚的寄存器/协议字段与集成测试与抓包回放的观测点放到同一证据目录。（记录 S8382-1435/1） 风险前置检查：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互；同时避免 OTA 分区大小小于新镜像或分区表未更新。两项都要写成失败注入或回归用例（补充：见「从用例到证据：OTA 升级集成测试与抓包回放」）。（记录 S8382-1435/2）

在 D06-new-024 的核查（编号 S8382-1435）中，HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启。在 D06-new-024 的证据表中补一行：典型故障现象：OTA 返回 HTTP 404/证书错误（编号 S8382-1435）。在 D06-new-024 的证据表中补一行：典型故障现象：新固件启动崩溃后被回滚（编号 S8382-1435）。

执行集成测试与抓包回放时注意：日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff；最终由 D06-new-024 的清单核验（S8382-1435）。在执行记录中补充：日志样例：I (8200) esp_ota_ops: Written 1024/1024 KB，并由 D06-new-024 的验收清单核对（S8382-1435）。对 D06-new-024 的预算口径（S8382-1435）：输入 1702 token、输出 342 token、折算 USD 0.000921；伴随 0x715E/110 B/-62 dBm/4 s 的复算参数（补充：见「从用例到证据：OTA 升级集成测试与抓包回放」）。

关键参数包括 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…，寄存器/协议字段涉及 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「从用例到证据：OTA 升级集成测试与抓包回放」）。（记录 S8382-1435/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类无线 OTA 升级、签名与回滚故障先读本页清单避免重复踩坑。（记录 S8382-1435/4）

围绕 D06-new-024，OTA 分区大小小于新镜像或分区表未更新；该条对应记录编号 S8382-1435。针对集成测试与抓包回放的落地：写入后未调用 esp_ota_set_boot_partition 或未确认有效；把 D06-new-024 的判定结果写入 S8382-1435。现场记录要点：抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出；填写时附上 D06-new-024 与编号 S8382-1435。对 D06-new-024 的预算口径（S8382-1435）：输入 1702 token、输出 342 token、折算 USD 0.000921；伴随 0x715E/110 B/-62 dBm/4 s 的复算参数（补充：见「从用例到证据：OTA 升级集成测试与抓包回放」）。

D06-new-024 把「从用例到证据：OTA 升级集成测试与抓包回放」当作可验证工程：对象无线 OTA 升级、签名与回滚，方法集成测试与抓包回放，预算口径种子 8382 示例：帧长 110 B、CRC16=0x715E、RSSI -62 dBm、退避 4 s、输入约 1702 token/输出约 342 token（示例单价折算 USD 0.000921）。（记录 S8382-1435/5） 对 D06-new-024 的预算口径（S8382-1435）：输入 1702 token、输出 342 token、折算 USD 0.000921；伴随 0x715E/110 B/-62 dBm/4 s 的复算参数。最终交付包含：证据包、命令记录、种子 8382 示例：帧长 110 B、CRC16=0x715E、RSSI -62 dBm、退避 4 s、输入约 1702 token/输出约 342 token（示例单价折算 USD 0.000921） 的预算说明、风险清单与验收签字。（记录 S8382-1435/6）

现场核对项（D06-new-024）：断网/断电注入后设备仍能回滚启动，同时保留 S8382-1435 的原始输出。针对集成测试与抓包回放的落地：录制正常与异常抓包为夹具；把 D06-new-024 的判定结果写入 S8382-1435。将集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。（D06-new-024） 列为 D06-new-024 的必填证据（编号 S8382-1435）。

## 方法要点（8 条）（D06-new-024）

1. **范围与完成定义。** 处理「从用例到证据：OTA 升级集成测试与抓包回放」时先固定完成定义：以 `idf.py partition-table && idf.py partition-table-flash` 复跑并满足「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。」，改动范围限定在无线 OTA 升级、签名与回滚，不顺手修改无关模块。记录 D06-new-024：对象无线 OTA 升级、签名与回滚，方法集成测试与抓包回放，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF OTA 升级文档，噪声日志先裁剪并保留行号。本页输入标识 ota-update-integration-replay，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 8382 示例：帧长 110 B、CRC16=0x715E、RSSI -62 dBm、退避 4 s、输入约 1702 token/输出约 342 token（示例单价折算 USD 0.000921）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8382 示例：帧长 110 B、CRC16=0x715E、RSSI -62 dBm、退避 4 s、输入约 1702 token/输出约 342 token（示例单价折算 USD 0.000921） 仅用于说明计算口径。核验口径 D06-new-024：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py partition-table && idf.py partition-table-flash` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D06-new-024：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。与异常路径；保留 `idf.py partition-table && idf.py partition-table-flash` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D06-new-024）：集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D06-new-024）：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互；次级风险 OTA 分区大小小于新镜像或分区表未更新。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D06-new-024）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D06-new-024）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 可执行示例与模板（D06-new-024）

以下命令按无线 OTA 升级、签名与回滚与集成测试与抓包回放的路径改写后执行，输出与版本需保存到证据目录（记录 D06-new-024）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 8382 示例：帧长 110 B、CRC16=0x715E、RSSI -62 dBm、退避 4 s、输入约 1702 token/输出约 342 token（示例单价折算 USD 0.000921）
sha256sum evidence_D06-new-024.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-new-024）

```python
# 测试方法：集成测试与抓包回放；对象：无线 OTA 升级、签名与回滚
CASES = [
    ("happy_path", "从 N-1 升到 N 后重启运行新版本且版本号正确", True),
    ("boundary_max", "断网/断电注入后设备仍能回滚启动", True),
    ("bad_input", "签名错误镜像被拒绝", False),
    ("weak_net", "断网 10 s → 可恢复", True),
]
for name, expected, ok in CASES:
    assert run_case(name) == ok, f"{name}: expected {expected}"
print(f"PASS {len(CASES)}/{len(CASES)}")
```

## 证据与判定表（D06-new-024）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「从用例到证据：OTA 升级集成测试与抓包回放」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「从用例到证据：OTA 升级集成测试与抓包回放」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「从用例到证据：OTA 升级集成测试与抓包回放」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「从用例到证据：OTA 升级集成测试与抓包回放」核对：集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS… | 是否满足「集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA…」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D06-new-024） |
| 检查维度 5 | 「从用例到证据：OTA 升级集成测试与抓包回放」核对：抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序… | 是否满足「抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D06-new-024） |

## 资源与成本口径（D06-new-024）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1702 token / 输出约 342 token | 按示例单价折算 USD 0.000921；种子 8382 示例：帧长 110 B、CRC16=0x715E、RSSI -62 dBm、退避 4 s、输入约 1702 token/输出约 342 token（示例单价折算 USD 0.000921） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -62 dBm，帧长 110 B，CRC16=0x715E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-new-024 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D06-new-024）

- **误区 1：** 把「集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-new-024）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D06-new-024）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D06-new-024）。纠正：HTTPS 服务器证书/时间校验失败（记录 D06-new-024）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 OTA 分区大小小于新镜像或分区表未更新，必须保留失败输出与 diff（D06-new-024）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D06-new-024）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8382 示例：帧长 110 B、CRC16=0x715E、RSSI -62 dBm、退避 4 s、输入约 1702 token/输出约 342 token（示例单价折算 USD 0.000921） 仅作口径说明，上板需仪器与环境记录（D06-new-024）。纠正：集成测试依赖公网 broker 导致不稳定；只断言最终状态不看协议交互（记录 D06-new-024）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-new-024）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D06-new-024）。

## 交付前自查（D06-new-024）

- [ ] 集成测试覆盖真实协议栈/模组交互：连接、重连、QoS1 重传、TLS 握手、OTA 下载与回滚。（D06-new-024）
- [ ] 抓包回放用固定 pcap 或字节序列喂给解析器，验证重传/乱序/分片下的确定输出。（D06-new-024）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D06-new-024）
- [ ] 断网/断电注入后设备仍能回滚启动（D06-new-024）
- [ ] 签名错误镜像被拒绝（D06-new-024）
- [ ] 连续 3 次升级-回滚 100% 可恢复（D06-new-024）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D06-new-024）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D06-new-024）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-new-024）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-new-024）

## 延伸阅读（D06-new-024）

- 同模块关联：[r05-020-lwip-tcp-weaknet-flaky.md](r05-020-lwip-tcp-weaknet-flaky.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 来源与核验日期（D06-new-024）

以下来源用于「从用例到证据：OTA 升级集成测试与抓包回放」 口径核对（记录 D06-new-024），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-024）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-024）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-024）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-024）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-024）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-024）

---

**上一篇**：[无线 OTA 升级、签名与回滚的属性测试与变异测试实战](./r05-023-ota-update-property-mutation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OTA 升级项目弱网与 Flaky 治理清单](./r05-025-ota-update-weaknet-flaky.md)
