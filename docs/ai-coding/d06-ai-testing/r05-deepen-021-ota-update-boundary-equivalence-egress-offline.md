---
title: "深化：无线 OTA 升级、签名与回滚边界值与等价类测试：测试设计——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「无线 OTA 升级、签名与回滚边界值与等价类测试：测试设计」补边界/变异/弱网用例、稳定性复跑与证据归档（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r05-021-ota-update-boundary-equivalence.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 无线 OTA 升级、签名与回滚边界值与等价类测试：测试设计——网络出口、代理与离线回退

「深化：无线 OTA 升级、签名与回滚边界值与等价类测试：测试设计——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-deepen-021）。本页按边界值与等价类测试组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值（补充：见「深化：无线 OTA 升级、签名与回滚边界值与等价类测试：测试设计——网络出口、代理与离线回退」）。」，核验日期 2026-12-16；算例口径种子 8104 示例：帧长 72 B、CRC16=0x4B28、RSSI -59 dBm、退避 16 s、输入约 1424 token/输出约 544 token（示例单价折算 USD 0.00108）。

## 对象、参数与验收锚点：深化：无线 OTA 升级、签名与回滚…（D06-deepen-021）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D06-deepen-021 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「无线 OTA 升级、签名与回滚边界值与等价类测试：测试设计」补边界/变异/弱网用例、稳定性复跑与证据归档 · 记录 D06-deepen-021 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D06-deepen-021 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D06-deepen-021 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D06-deepen-021 |
| 验收指标 | 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。· 记录 D06-deepen-021 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D06-deepen-021 |

## 硬件/网络参数速查：深化：无线 OTA 升级、签名与回滚…（D06-deepen-021）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D06-deepen-021） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8104 示例：帧长 72 B、CRC16=0x4B28、RSSI -59 dBm、退避 16 s、输入约 1424 token/输出约 544 token（示例单价折算 USD 0.00108） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-deepen-021 的版本、链接与复查周期 |

## 可核验事实（10 条）（D06-deepen-021）

- **事实 1：** 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。（D06-deepen-021）
- **事实 2：** 协议边界示例：MQTT Remaining Length 127/128/16383/16384 的 1/2/3 字节编码；ATT MTU 23 与 517。（D06-deepen-021）
- **事实 3：** 数值边界测试需包含 0、1、最大值、最大值+1、负数与类型上下界（int8/int16/uint32）。（D06-deepen-021）
- **事实 4：** 每个边界用例写明输入、期望输出/错误码与来源（规范条款或手册章节）。（D06-deepen-021）
- **事实 5：** 用参数化测试表驱动（pytest.mark.parametrize），失败信息打印具体参数与期望。（D06-deepen-021）
- **事实 6：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D06-deepen-021）
- **事实 7：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D06-deepen-021）
- **事实 8：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D06-deepen-021）
- **事实 9：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D06-deepen-021）
- **事实 10：** 种子 8104 示例：帧长 72 B、CRC16=0x4B28、RSSI -59 dBm、退避 16 s、输入约 1424 token/输出约 544 token（示例单价折算 USD 0.00108）（D06-deepen-021）

## 场景说明与限制条件：深化：无线 OTA 升级、签名与回滚…（D06-deepen-021）

面向无线 OTA 升级、签名与回滚的「深化：无线 OTA 升级、签名与回滚边界值与等价类测试：测试设计——网络出口、代理与离线回退」（D06-deepen-021）：先列边界值与等价类测试的输入/输出与判定阈值，再运行 `idf.py partition-table && idf.py partition-table-flash` 对照结果。（记录 S8104-3993/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S8104-3993/2）

工作底稿里应保留这一条：HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查（D06-deepen-021 / S8104-3993）。将典型故障现象：写到 99% 重启后仍运行旧版本列为 D06-deepen-021 的必填证据（编号 S8104-3993）。把以下内容写入 D06-deepen-021 的复现记录：日志样例：E (4210) esp_https_ota: HTTP client perform failed, code=0xffff（S8104-3993）。

结合无线 OTA 升级、签名与回滚的现场条件，日志样例：E (5100) esp_https_ota: Server certificate validation failed；在 D06-deepen-021 中以 `idf.py partition-table && idf.py partition-table-flash` 复验并登记 S8104-3993。面向无线 OTA 升级、签名与回滚的交叉验证：只测正常值不测最大/超长/非法；期望值照抄实现而非规范，与 S8104-3993 对应的日志/抓包时间窗一并归档（D06-deepen-021）。记录 D06-deepen-021/S8104-3993 的示例参数：72 B 帧、0x4B28 校验、-59 dBm、16 s 退避、1424/544 token（USD 0.00108）。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「深化：无线 OTA 升级、签名与回滚边界值与等价类测试：测试设计——网络出口、代理与离线回退」）。（记录 S8104-3993/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D06-deepen-021 记录不得只留结论。（记录 S8104-3993/4）

工作底稿里应保留这一条：HTTPS 服务器证书/时间校验失败（D06-deepen-021 / S8104-3993）。把上述事实落到无线 OTA 升级、签名与回滚场景：等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值，最终以 `idf.py partition-table && idf.py partition-table-flash` 输出复核（D06-deepen-021 / S8104-3993）。记录 D06-deepen-021 的关键前提：从 N-1 升到 N 后重启运行新版本且版本号正确；对应 S8104-3993 的证据文件。对 D06-deepen-021 的预算口径（S8104-3993）：输入 1424 token、输出 544 token、折算 USD 0.00108；伴随 0x4B28/72 B/-59 dBm/16 s 的复算参数。

页面 D06-deepen-021 面向需要交付结果的读者：核心是无线 OTA 升级、签名与回滚的边界值与等价类测试，参数按 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 核对，种子 8104 示例：帧长 72 B、CRC16=0x4B28、RSSI -59 dBm、退避 16 s、输入约 1424 token/输出约 544 token（示例单价折算 USD 0.00108）。（记录 S8104-3993/5） 对 D06-deepen-021 的预算口径（S8104-3993）：输入 1424 token、输出 544 token、折算 USD 0.00108；伴随 0x4B28/72 B/-59 dBm/16 s 的复算参数。遗留项须写清影响范围、临时绕过方式与到期复查日；D06-deepen-021 记录不得只留结论。（记录 S8104-3993/6）

现场核对项（D06-deepen-021）：从规范提取输入域与边界点，同时保留 S8104-3993 的原始输出。从风险控制角度，运行并将失败用例转为回归测试；在 D06-deepen-021 中把它写成失败注入或回归用例（S8104-3993）。记录 D06-deepen-021 的关键前提：协议边界示例：MQTT Remaining Length 127/128/16383/16384 的 1/2/3 字节编码；ATT MTU 23 与 517。（D06-deepen-021）；对应 S8104-3993 的证据文件。

## 关键要点（8 条）（D06-deepen-021）

1. **范围与完成定义。** 「深化：无线 OTA 升级、签名与回滚边界值与等价类测试：测试设计——网络出口、代理与离线回退」的第一约束是边界：对象无线 OTA 升级、签名与回滚，方法边界值与等价类测试，禁止把示例值当实测，任何范围外优化另立任务。记录 D06-deepen-021：对象无线 OTA 升级、签名与回滚，方法边界值与等价类测试，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 ota-update-boundary-equivalence-egress-offline，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 8104 示例：帧长 72 B、CRC16=0x4B28、RSSI -59 dBm、退避 16 s、输入约 1424 token/输出约 544 token（示例单价折算 USD 0.00108）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF OTA 升级文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D06-deepen-021：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py partition-table && idf.py partition-table-flash` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D06-deepen-021：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D06-deepen-021）：等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D06-deepen-021）：只测正常值不测最大/超长/非法；期望值照抄实现而非规范；次级风险 OTA 分区大小小于新镜像或分区表未更新。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 8104 示例：帧长 72 B、CRC16=0x4B28、RSSI -59 dBm、退避 16 s、输入约 1424 token/输出约 544 token（示例单价折算 USD 0.00108） 记录。边界记录（D06-deepen-021）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py partition-table && idf.py partition-table-flash` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D06-deepen-021）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D06-deepen-021）

以下命令按无线 OTA 升级、签名与回滚与边界值与等价类测试的路径改写后执行，输出与版本需保存到证据目录（记录 D06-deepen-021）（补充：见「深化：无线 OTA 升级、签名与回滚边界值与等价类测试：测试设计——网络出口、代理与离线回退」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 8104 示例：帧长 72 B、CRC16=0x4B28、RSSI -59 dBm、退避 16 s、输入约 1424 token/输出约 544 token（示例单价折算 USD 0.00108）
sha256sum evidence_D06-deepen-021.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-deepen-021）

```python
# 测试方法：边界值与等价类测试；对象：无线 OTA 升级、签名与回滚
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

## 检查维度对照（D06-deepen-021）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：无线 OTA 升级、签名与回滚…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：无线 OTA 升级、签名与回滚…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：无线 OTA 升级、签名与回滚…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：无线 OTA 升级、签名与回滚…」核对：等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节… | 是否满足「等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值… | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D06-deepen-021） |
| 检查维度 5 | 「深化：无线 OTA 升级、签名与回滚…」核对：协议边界示例：MQTT Remaining Length 127… | 是否满足「协议边界示例：MQTT Remaining Length 127/128/16383…」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D06-deepen-021） |

## 成本与时间口径（D06-deepen-021）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1424 token / 输出约 544 token | 按示例单价折算 USD 0.00108；种子 8104 示例：帧长 72 B、CRC16=0x4B28、RSSI -59 dBm、退避 16 s、输入约 1424 token/输出约 544 token（示例单价折算 USD 0.00108） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -59 dBm，帧长 72 B，CRC16=0x4B28 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-deepen-021 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D06-deepen-021）

- **误区 1：** 把「只测正常值不测最大/超长/非法；期望值照抄实现而非规范」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-deepen-021）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D06-deepen-021）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D06-deepen-021）。纠正：HTTPS 服务器证书/时间校验失败（记录 D06-deepen-021）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 OTA 分区大小小于新镜像或分区表未更新，必须保留失败输出与 diff（D06-deepen-021）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D06-deepen-021）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8104 示例：帧长 72 B、CRC16=0x4B28、RSSI -59 dBm、退避 16 s、输入约 1424 token/输出约 544 token（示例单价折算 USD 0.00108） 仅作口径说明，上板需仪器与环境记录（D06-deepen-021）。纠正：只测正常值不测最大/超长/非法；期望值照抄实现而非规范（记录 D06-deepen-021）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-deepen-021）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D06-deepen-021）。

## 验收检查清单（D06-deepen-021）

- [ ] 等价类划分覆盖有效/无效输入：空、1 字节、最大长度、超长 1 字节、非法字符、边界数值。（D06-deepen-021）
- [ ] 协议边界示例：MQTT Remaining Length 127/128/16383/16384 的 1/2/3 字节编码；ATT MTU 23 与 517。（D06-deepen-021）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D06-deepen-021）
- [ ] 断网/断电注入后设备仍能回滚启动（D06-deepen-021）
- [ ] 签名错误镜像被拒绝（D06-deepen-021）
- [ ] 连续 3 次升级-回滚 100% 可恢复（D06-deepen-021）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D06-deepen-021）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D06-deepen-021）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-deepen-021）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-deepen-021）

## 相关页面（D06-deepen-021）

- 基础页：[r05-021-ota-update-boundary-equivalence.md](r05-021-ota-update-boundary-equivalence.md)
- 同模块关联：[r05-deepen-018-lwip-tcp-property-mutation-weaknet-stress.md](r05-deepen-018-lwip-tcp-property-mutation-weaknet-stress.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 引用来源与核验（D06-deepen-021）

以下来源用于「深化：无线 OTA 升级、签名与回滚边界值与等价类测试：…」 口径核对（记录 D06-deepen-021），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-021）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-021）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-021）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-021）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-021）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-021）

---

**上一篇**：[LwIP/TCP项目弱网与 Flaky 治理清单——团队交接与知识沉淀](./r05-deepen-020-lwip-tcp-weaknet-flaky-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[TDD 红绿重构循环模板：OTA 升级验证矩阵——抓包/串口命令审批与沙箱](./r05-deepen-022-ota-update-tdd-red-green-capture-perm.md)
