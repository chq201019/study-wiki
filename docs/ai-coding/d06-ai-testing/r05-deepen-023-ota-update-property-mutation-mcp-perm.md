---
title: "深化：无线 OTA 升级、签名与回滚的属性测试与变异测试实战——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕「无线 OTA 升级、签名与回滚的属性测试与变异测试实战」补边界/变异/弱网用例、稳定性复跑与证据归档（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "ota-update", "topic/ota"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r05-023-ota-update-property-mutation.md"
sources:
  - "ESP-IDF OTA 升级文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 分区表文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Secure Boot v2 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF esp_http_client 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 系统时间文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9110 HTTP 语义 · https://www.rfc-editor.org/rfc/rfc9110.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 无线 OTA 升级、签名与回滚的属性测试与变异测试实战——MCP 工具权限与数据外发

「深化：无线 OTA 升级、签名与回滚的属性测试与变异测试实战——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「无线 OTA 升级、签名与回滚」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D06-deepen-023）。本页按属性测试与变异测试组织：验收命令为 `idf.py partition-table && idf.py partition-table-flash`，通过标准为「属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态（补充：见「深化：无线 OTA 升级、签名与回滚的属性测试与变异测试实战——MCP 工具权限与数据外发」）。」，核验日期 2026-12-16；算例口径种子 8298 示例：帧长 26 B、CRC16=0x834A、RSSI -88 dBm、退避 8 s、输入约 1618 token/输出约 258 token（示例单价折算 USD 0.000795）。

## 场景锚点与输入事实：深化：无线 OTA 升级、签名与回滚的属…（D06-deepen-023）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 无线 OTA 升级、签名与回滚 · 记录 D06-deepen-023 |
| 主题焦点 | MCP 工具权限与数据外发：围绕「无线 OTA 升级、签名与回滚的属性测试与变异测试实战」补边界/变异/弱网用例、稳定性复跑与证据归档 · 记录 D06-deepen-023 |
| 关键参数/锚点 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… · 记录 D06-deepen-023 |
| 寄存器/环境/约束 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… · 记录 D06-deepen-023 |
| 主验证命令 | `idf.py partition-table && idf.py partition-table-flash` · 记录 D06-deepen-023 |
| 验收指标 | 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。· 记录 D06-deepen-023 |
| 适用版本/核验日期 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区…；核验日期：2026-12-16 · 记录 D06-deepen-023 |

## 关键字段与命令速查表：深化：无线 OTA 升级、签名与回滚的属性测…（D06-deepen-023）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 OTA（ota_0/ota_1/otadata）/ STM32G4 双 Bank/自定义 bootloader / Linux A/B 分区 + RAUC/SWUpdate | 页面对象 OTA 升级（D06-deepen-023） |
| 关键参数与范围 | ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态 NEW→PENDING_VERIFY→VALID/ABORTED；HTTPS 证书校验与 SNTP 时间 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED；esp_ota_mark_app_valid_cancel_rollback 确认… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | HTTPS OTA 握手 0.5–2 s、下载 100 KB–2 MB 数秒到数十秒、擦除 4 KB 块 20–50 ms、重启切换 <2 s；失败回滚需一次重启 | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | UART0 日志、USB 烧录口、分区表偏移 0x8000、nVS 0x9000（示例，按分区表 CSV）、供电 3.3 V 峰值余量 ≥500 mA | 按板级设计与数据手册检查 |
| 常用命令 | idf.py partition-table && idf.py partition-table-flash ; curl -I --max-time 10 https://ota.example/fw.bin ; openssl dgst -sha256 build/app.bin | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (4210) esp_https_ota: HTTP client perform failed, code=0xffff ; E (5100) esp_https_ota: Server certificate validation failed ; I (8200) esp_ota_ops: Written 1024/1024… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | HTTPS OTA 服务器 + 自签/正式证书 + 断网/断电注入 + 串口日志 + 抓包看 TLS 与 Range + 分区表检查 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8298 示例：帧长 26 B、CRC16=0x834A、RSSI -88 dBm、退避 8 s、输入约 1618 token/输出约 258 token（示例单价折算 USD 0.000795） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-ota；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D06-deepen-023 的版本、链接与复查周期 |

## 核验事实列表（D06-deepen-023）

- **事实 1：** 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。（D06-deepen-023）
- **事实 2：** 变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-deepen-023）
- **事实 3：** 随机种子固定并记录，失败时输出最小反例（shrinking）便于复现。（D06-deepen-023）
- **事实 4：** 属性测试适合字节编解码、CRC、地址压缩、分片重组与 topic 匹配等纯逻辑。（D06-deepen-023）
- **事实 5：** 变异存活说明断言不足或缺少边界用例，应补测试而非忽略。（D06-deepen-023）
- **事实 6：** ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D06-deepen-023）
- **事实 7：** ESP-IDF app 镜像头 magic 为 0xE9；esp_ota_end 会校验镜像并可能返回 ESP_ERR_OTA_VALIDATE_FAILED。（D06-deepen-023）
- **事实 8：** 启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚。（D06-deepen-023）
- **事实 9：** esp_ota_get_state_partition 可返回 ESP_OTA_IMG_NEW、PENDING_VERIFY、VALID、INVALID、ABORTED 或 UNDEFINED。（D06-deepen-023）
- **事实 10：** 种子 8298 示例：帧长 26 B、CRC16=0x834A、RSSI -88 dBm、退避 8 s、输入约 1618 token/输出约 258 token（示例单价折算 USD 0.000795）（D06-deepen-023）

## 工程边界与上下文：深化：无线 OTA 升级、签名与回滚的属…（D06-deepen-023）

D06-deepen-023 把「深化：无线 OTA 升级、签名与回滚的属性测试与变异测试实战——MCP 工具权限与数据外发」当作可验证工程：对象无线 OTA 升级、签名与回滚，方法属性测试与变异测试，预算口径种子 8298 示例：帧长 26 B、CRC16=0x834A、RSSI -88 dBm、退避 8 s、输入约 1618 token/输出约 258 token（示例单价折算 USD 0.000795）。（记录 S8298-7240/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S8298-7240/2）

现场核对项（D06-deepen-023）：OTA 分区大小小于新镜像或分区表未更新，同时保留 S8298-7240 的原始输出。工作底稿里应保留这一条：写入后未调用 esp_ota_set_boot_partition 或未确认有效（D06-deepen-023 / S8298-7240）（补充：见「深化：无线 OTA 升级、签名与回滚的属性测试与变异测试实战——MCP 工具权限与数据外发」）。在 D06-deepen-023 的证据表中补一行：变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%（编号 S8298-7240）。

在执行记录中补充：从 N-1 升到 N 后重启运行新版本且版本号正确，并由 D06-deepen-023 的验收清单核对（S8298-7240）。在无线 OTA 升级、签名与回滚任务里，列出模块不变量与输入生成器，随后用 D06-deepen-023/S8298-7240 的记录对照预期。本页 S8298-7240 复算样例：0x834A（CRC16）、26 B 载荷、-88 dBm、8 s、1618/258 token、USD 0.000795，记录于 D06-deepen-023。

事实依据来自 ESP-IDF OTA 升级文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…（补充：见「深化：无线 OTA 升级、签名与回滚的属性测试与变异测试实战——MCP 工具权限与数据外发」）。（记录 S8298-7240/3） 本页 D06-deepen-023 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S8298-7240/4）

把以下内容写入 D06-deepen-023 的复现记录：注入变异体运行测试套件统计杀死率（S8298-7240）。针对属性测试与变异测试的落地：变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-deepen-023）；把 D06-deepen-023 的判定结果写入 S8298-7240。工作底稿里应保留这一条：属性测试适合字节编解码、CRC、地址压缩、分片重组与 topic 匹配等纯逻辑（补充：见「深化：无线 OTA 升级、签名与回滚的属性测试与变异测试实战——MCP 工具权限与数据外发」）。（D06-deepen-023）（D06-deepen-023 / S8298-7240）。记录 D06-deepen-023/S8298-7240 的示例参数：26 B 帧、0x834A 校验、-88 dBm、8 s 退避、1618/258 token（USD 0.000795）。

页面 D06-deepen-023 面向需要交付结果的读者：核心是无线 OTA 升级、签名与回滚的属性测试与变异测试，参数按 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 核对，种子 8298 示例：帧长 26 B、CRC16=0x834A、RSSI -88 dBm、退避 8 s、输入约 1618 token/输出约 258 token（示例单价折算 USD 0.000795）。（记录 S8298-7240/5） 本页 S8298-7240 复算样例：0x834A（CRC16）、26 B 载荷、-88 dBm、8 s、1618/258 token、USD 0.000795，记录于 D06-deepen-023。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类无线 OTA 升级、签名与回滚故障先读本页清单避免重复踩坑（补充：见「深化：无线 OTA 升级、签名与回滚的属性测试与变异测试实战——MCP 工具权限与数据外发」）。（记录 S8298-7240/6）

对 D06-deepen-023 的验收而言，ESP-IDF OTA 需要 ota_0、ota_1 与 otadata 分区，otadata 保存当前启动分区与序列号，可通过 idf.py partition-table 查看。（D06-deepen-023）；核对通过后登记 S8298-7240。把上述事实落到无线 OTA 升级、签名与回滚场景：启用 CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE 后，新固件首次启动处于 PENDING_VERIFY，必须调用 esp_ota_mark_app_valid_cancel_rollback 才算确认，否则重启回滚（补充：见「深化：无线 OTA 升级、签名与回滚的属性测试与变异测试实战——MCP 工具权限与数据外发」）。（D06-deepen-023），最终以 `idf.py partition-table && idf.py partition-table-flash` 输出复核（D06-deepen-023 / S8298-7240）。检查 D06-deepen-023 时不要漏掉：种子 8298 示例：帧长 26 B、CRC16=0x834A、RSSI -88 dBm、退避 8 s、输入约 1618 token/输出约 258 token（示例单价折算 USD 0.000795）（D06-deepen-023）；把它对应到编号 S8298-7240 的命令输出。

## 实践要点速览（8 条）（D06-deepen-023）

1. **范围与完成定义。** 处理「深化：无线 OTA 升级、签名与回滚的属性测试与变异测试实战——MCP 工具权限与数据外发」时先固定完成定义：以 `idf.py partition-table && idf.py partition-table-flash` 复跑并满足「属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。」，改动范围限定在无线 OTA 升级、签名与回滚，不顺手修改无关模块。记录 D06-deepen-023：对象无线 OTA 升级、签名与回滚，方法属性测试与变异测试，验收命令 `idf.py partition-table && idf.py partition-table-flash`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 ota-update-property-mutation-mcp-perm，来源锚点 ESP-IDF OTA 升级文档，算例/预算种子 8298 示例：帧长 26 B、CRC16=0x834A、RSSI -88 dBm、退避 8 s、输入约 1618 token/输出约 258 token（示例单价折算 USD 0.000795）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8298 示例：帧长 26 B、CRC16=0x834A、RSSI -88 dBm、退避 8 s、输入约 1618 token/输出约 258 token（示例单价折算 USD 0.000795） 仅用于说明计算口径。核验口径 D06-deepen-023：ESP-IDF 分区表 ota_0/ota_1/otadata；app 分区块 4 KB；镜像头 magic 0xE9；SHA-256 校验；签名 Secure Boot v2；回滚状态…；寄存器/字段 esp_ota_get_state_partition 状态：ESP_OTA_IMG_NEW / PENDING_VERIFY / VALID / INVALID / ABORTED / UNDEFINED…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `idf.py partition-table && idf.py partition-table-flash` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D06-deepen-023：先执行 `idf.py partition-table && idf.py partition-table-flash` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D06-deepen-023）：属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率；次级风险：OTA 分区大小小于新镜像或分区表未更新。两者都应写成反例/失败注入并加入回归集。反例记录（D06-deepen-023）：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率；次级风险 OTA 分区大小小于新镜像或分区表未更新。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D06-deepen-023）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D06-deepen-023）：下次重跑 `idf.py partition-table && idf.py partition-table-flash`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D06-deepen-023）

以下命令按无线 OTA 升级、签名与回滚与属性测试与变异测试的路径改写后执行，输出与版本需保存到证据目录（记录 D06-deepen-023）（补充：见「深化：无线 OTA 升级、签名与回滚的属性测试与变异测试实战——MCP 工具权限与数据外发」）。

```bash
idf.py partition-table && idf.py partition-table-flash
curl -I --max-time 10 https://ota.example/fw.bin
openssl dgst -sha256 build/app.bin
python3 -m esptool --chip esp32s3 -p /dev/ttyUSB0 flash_id
pytest -q --maxfail=1
ctest --output-on-failure
# 证据保存与校验：种子 8298 示例：帧长 26 B、CRC16=0x834A、RSSI -88 dBm、退避 8 s、输入约 1618 token/输出约 258 token（示例单价折算 USD 0.000795）
sha256sum evidence_D06-deepen-023.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 表驱动用例骨架（D06-deepen-023）

```python
# 测试方法：属性测试与变异测试；对象：无线 OTA 升级、签名与回滚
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

## 判定矩阵与证据（D06-deepen-023）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：无线 OTA 升级、签名与回滚的属性测试与变异…」核对：HTTP 404/超时 | URL 路径/版本号错误或服务器不可达 | curl -I + 抓包 443 | 返回 200 且 Content-Length 与镜像大小一致 |
| 检查维度 2 | 「深化：无线 OTA 升级、签名与回滚的属性测试与变异…」核对：证书校验失败 | 系统时间未同步或 CA 不匹配 | 串口时间日志 + openssl s_client | SNTP 已同步且证书链/主机名校验通过 |
| 检查维度 3 | 「深化：无线 OTA 升级、签名与回滚的属性测试与变异…」核对：写完后版本未变 | boot 分区未设置或 otadata 未更新 | esp_ota_get_boot_partition + 分区表 | set_boot_partition 后重启进入新分区 |
| 检查维度 4 | 「深化：无线 OTA 升级、签名与回滚的属性测试与变异…」核对：属性测试用随机输入验证不变量：如 decode(encode(x)… | 是否满足「属性测试用随机输入验证不变量：如 decode(encode(x))==x… | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D06-deepen-023） |
| 检查维度 5 | 「深化：无线 OTA 升级、签名与回滚的属性测试与变异…」核对：变异测试通过故意改错代码（运算符/边界/常量… | 是否满足「变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率…」 | 命令 `idf.py partition-table && idf.py… | 通过 / 需复核（D06-deepen-023） |

## 资源与成本口径（D06-deepen-023）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1618 token / 输出约 258 token | 按示例单价折算 USD 0.000795；种子 8298 示例：帧长 26 B、CRC16=0x834A、RSSI -88 dBm、退避 8 s、输入约 1618 token/输出约 258 token（示例单价折算 USD 0.000795） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -88 dBm，帧长 26 B，CRC16=0x834A | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D06-deepen-023 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D06-deepen-023）

- **误区 1：** 把「随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D06-deepen-023）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D06-deepen-023）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF OTA 升级文档的适用版本/章节需与无线 OTA 升级、签名与回滚匹配（D06-deepen-023）。纠正：HTTPS 服务器证书/时间校验失败（记录 D06-deepen-023）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 OTA 分区大小小于新镜像或分区表未更新，必须保留失败输出与 diff（D06-deepen-023）。纠正：写入后未调用 esp_ota_set_boot_partition 或未确认有效（记录 D06-deepen-023）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8298 示例：帧长 26 B、CRC16=0x834A、RSSI -88 dBm、退避 8 s、输入约 1618 token/输出约 258 token（示例单价折算 USD 0.000795） 仅作口径说明，上板需仪器与环境记录（D06-deepen-023）。纠正：随机测试未固定种子无法复现；只追求用例数量不检查变异杀死率（记录 D06-deepen-023）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D06-deepen-023）。纠正：OTA 分区大小小于新镜像或分区表未更新（记录 D06-deepen-023）。

## 签字前检查（D06-deepen-023）

- [ ] 属性测试用随机输入验证不变量：如 decode(encode(x))==x、校验和自校验、状态机不进入非法态。（D06-deepen-023）
- [ ] 变异测试通过故意改错代码（运算符/边界/常量）检查测试是否能杀死变异体，目标变异杀死率 ≥60%。（D06-deepen-023）
- [ ] 从 N-1 升到 N 后重启运行新版本且版本号正确（D06-deepen-023）
- [ ] 断网/断电注入后设备仍能回滚启动（D06-deepen-023）
- [ ] 签名错误镜像被拒绝（D06-deepen-023）
- [ ] 连续 3 次升级-回滚 100% 可恢复（D06-deepen-023）
- [ ] 已保存 `idf.py partition-table && idf.py partition-table-flash` 的原始输出、退出码与版本/日期（2026-12-16）（D06-deepen-023）
- [ ] 已核对 ESP-IDF OTA 升级文档的适用版本/章节并标注来源（D06-deepen-023）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D06-deepen-023）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D06-deepen-023）

## 相关页面（D06-deepen-023）

- 基础页：[r05-023-ota-update-property-mutation.md](r05-023-ota-update-property-mutation.md)
- 同模块关联：[r05-deepen-002-wifi-provision-tdd-red-green-audit-license.md](r05-deepen-002-wifi-provision-tdd-red-green-audit-license.md)
- 跨模块阅读 D09：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)

## 引用来源与核验（D06-deepen-023）

以下来源用于「深化：无线 OTA 升级、签名与回滚的属性测试与变异测试实战——…」 口径核对（记录 D06-deepen-023），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF OTA 升级文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/ota.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-023）
- ESP-IDF 分区表文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/partition-tables.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-023）
- ESP-IDF Secure Boot v2 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/security/secure-boot-v2.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-023）
- ESP-IDF esp_http_client 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/protocols/esp_http_client.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-023）
- ESP-IDF 系统时间文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/system_time.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-023）
- RFC 9110 HTTP 语义：[https://www.rfc-editor.org/rfc/rfc9110.html](https://www.rfc-editor.org/rfc/rfc9110.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-023）

---

**上一篇**：[TDD 红绿重构循环模板：OTA 升级验证矩阵——抓包/串口命令审批与沙箱](./r05-deepen-022-ota-update-tdd-red-green-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-001-d06-unit-ring-buffer](./r06-001-d06-unit-ring-buffer.md)
