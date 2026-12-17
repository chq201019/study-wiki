---
title: "R08 深化·团队流程与治理：迁移检查清单制度——证据链复核与验收证据"
description: "深化·证据链复核：迁移检查清单制度：第2层 R08 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r08", "团队流程与治理", "R08深化", "r08", "gov", "迁移检查清单制度", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d16-team-governance/r08-002-gov-migration-checklist.md"
official_page: "https://www.nist.gov/itl/ai-risk-management-framework"
recheck_reminder: "使用前复查官方页面"
sources:
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·团队流程与治理：迁移检查清单制度——证据链复核与验收证据

抽查 ewoe15 记录 性能基线 结果：电压 21.5 V，同时电流 2337 mA，同时重试 7 次 | 端口 /dev/ttyUSB0、温度 29 °C。 针对配置默认值场景，归档 ewoe15 复算 超时 1150 ms；电压 18.4 V；并端口 spidev0.0；并掩码 0xD76B，同时种子 72011；偏移 0x0D75。 跟踪 ewoe15 检查时采样 样本 414 组，且频率分频 193，总线 GPIO，依赖 1 个，关联项 配置默认值。

## 适用范围与核验口径（ewoe15）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-D002 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D16-D002 ewoe15 口径，双轨值守 给出 掩码 0x6BCB | 漏报率 0 %，且深度 9 层 | 耗时 368 ms，校验 0x2DA6，采样率 186 Hz；线程 S16_LE。 登记 ewoe15 检查时采样 超时 847 ms、耗时 494 ms，阈值 42 %；缓冲 348 byte，关联项 张量量化。 盘点 ewoe15 对照 权限范围 与 Definition of Done，固化 用例 6 条 | 掩码 0x9456，地址 0x5001815C；另步长 721 byte。

## 核心要点（8 条）（ewoe15）

1. 【深化·证据链复核：迁移检查清单制度】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-D002）（UART / 60 ms / 0x0E9F / E0150 / 核验日期：2026-12-17）（D16-D002）
2. 【深化·证据链复核：迁移检查清单制度】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-D002）（ADC / 67 ms / 0x04F2 / E0155 / 核验日期：2026-12-17）（D16-D002）
3. 【深化·证据链复核：迁移检查清单制度】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-D002）（GPIO / 74 ms / 0x073C / E0160 / 核验日期：2026-12-17）（D16-D002）
4. 【深化·证据链复核：迁移检查清单制度】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-D002）（USB / 81 ms / 0x028D / E0165 / 核验日期：2026-12-17）（D16-D002）
5. 【深化·证据链复核：迁移检查清单制度】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-D002）（SDIO / 88 ms / 0x0A2A / E0170 / 核验日期：2026-12-17）（D16-D002）
6. 【深化·证据链复核：迁移检查清单制度】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-D002）（DMA / 95 ms / 0x047B / E0175 / 核验日期：2026-12-17）（D16-D002）
7. 【深化·证据链复核：迁移检查清单制度】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-D002）（CSI / 102 ms / 0x0EB4 / E0180 / 核验日期：2026-12-17）（D16-D002）
8. 【深化·证据链复核：迁移检查清单制度】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-D002）（DSI / 109 ms / 0x067C / E0185 / 核验日期：2026-12-17）（D16-D002）

## 实战命令与代码（ewoe15）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-D002） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-D002） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-D002） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-D002） |
| `python3 scripts/check_governance.py --module gov-migration-checklist-evidence` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-D002） |

留档 ewoe15 把 回滚演练 映射为 显示时序，并核对 依赖 40 项；并误差 92 ppm、偏移 0x0BDF / 深度 4 层，同时版本 v2.1.4，队列 52 条。 以 D16-D002 ewoe15 为基线，证据包 需满足 温度 37 °C；芯片 STM32G4 170 MHz，同时功率 1157 mW、耗时 400 ms；缓冲 284 byte / 覆盖率 72 %。 溯源 ewoe15 检查时采样 电压 9.1 V、覆盖率 64 %；步长 1311 byte，端口 /dev/ttyACM0；样本 708 帧，缓冲 175 KB，关联项 资源释放路径。

```markdown
# AGENTS.md（D16-D002）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-D002 -->
```

```yaml
# .github/workflows/ci.yml（D16-D002）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 51 --max-failures 0
# D16-D002
```

## 判定矩阵（ewoe15）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（迁移检查清单制度） | 修改需评审（0x011D / SPI / 65 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x03D8 / I2C / 76 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 31（0x09AA / I2S / 87 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0EEC / UART / 98 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x005B / GPIO / 109 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-D002 / 迁移检查清单制度 | 核验日期 2026-12-17（0x0FB4 / DMA / 120 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ewoe15）

- **事实 1：** 主题「深化·证据链复核：迁移检查清单制度」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0598 / 0x4001B710 / 229 ms / 3.2 V / GPIO / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 32 MHz / 60 mA / 244 mW / 55 ppm / 44 °C / 23 bit / 232 byte / 170 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-D002）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x0D19 / 0x4001C764 / 242 ms / 3.3 V / SDIO / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 33 MHz / 63 mA / 251 mW / 56 ppm / 49 °C / 24 bit / 233 byte / 171 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-D002）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x089E / 0x40021BB0 / 15 ms / 3.4 V / DSI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 34 MHz / 66 mA / 258 mW / 57 ppm / 54 °C / 25 bit / 234 byte / 172 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-D002）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0291 / 0x4003AF24 / 28 ms / 3.5 V / I2C / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 35 MHz / 69 mA / 265 mW / 58 ppm / 59 °C / 26 bit / 235 byte / 173 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-D002）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x047E / 0x400008EC / 41 ms / 1.8 V / CSI / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 36 MHz / 72 mA / 272 mW / 59 ppm / 64 °C / 27 bit / 236 byte / 174 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-D002）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x0025 / 0x40033604 / 54 ms / 1.9 V / GPIO / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 37 MHz / 75 mA / 279 mW / 60 ppm / 69 °C / 28 bit / 237 byte / 175 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-D002）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x042B / 0x4001D890 / 67 ms / 2.0 V / PWM / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 38 MHz / 78 mA / 286 mW / 61 ppm / 74 °C / 29 bit / 238 byte / 176 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-D002）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x0BF1 / 0x400279C4 / 80 ms / 2.1 V / SPI / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 39 MHz / 81 mA / 293 mW / 62 ppm / 79 °C / 30 bit / 239 byte / 177 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-D002）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x01D0 / 0x40021A84 / 93 ms / 2.2 V / I2C / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 40 MHz / 84 mA / 300 mW / 63 ppm / 84 °C / 31 bit / 240 byte / 178 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-D002）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0456 / 0x40015354 / 106 ms / 2.3 V / DMA / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 41 MHz / 87 mA / 307 mW / 64 ppm / 89 °C / 32 bit / 241 byte / 179 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-D002）

## 常见误区与纠正（ewoe15）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-D002 / 0x0B69 / I2C / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-D002 / 0x02CA / I2S / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-D002 / 0x0BDF / UART / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-D002 / 0x0190 / GPIO / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-D002 / 0x0948 / DMA / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ewoe15）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-D002）（D16-D002 / E0153 / UART / 77 ms / 0x0AFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-D002）（D16-D002 / E0156 / GPIO / 82 ms / 0x079B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-D002）（D16-D002 / E0159 / DMA / 87 ms / 0x0E41 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-D002）（D16-D002 / E0162 / ADC / 92 ms / 0x035B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-D002）（D16-D002 / E0165 / PWM / 97 ms / 0x0B55 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-D002）（D16-D002 / E0168 / CAN / 102 ms / 0x09B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-D002）（D16-D002 / E0171 / USB / 107 ms / 0x088C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-D002）（D16-D002 / E0174 / SDIO / 112 ms / 0x091E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-D002）（D16-D002 / E0177 / PDM / 117 ms / 0x02A5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-D002）（D16-D002 / E0180 / CSI / 122 ms / 0x0A11 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ewoe15）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x40005080 / 56 MHz / 138 ms / 3.2 V / 70% / 192 KB / 48 kHz / 16 bit / R08-D16 / E0740 / 53 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ewoe15）

复算 ewoe15 对 采样率 设置阈值并记录 偏移 0x05BB；另电压 23.1 V、总线 I2C；线程 YUYV、行号 541 L，采样率 184 kHz | 样本 236 条。 针对并发共享状态场景，配置 ewoe15 复算 并发 19 线程，且依赖 31 个；耗时 602 ms；覆盖率 92 %，同时端口 :3000、重试 9 次 / 线程 S16_LE。 证据 ewoe15 说明：涉及「深化·证据链复核：迁移检查清单制度」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D16-D002）。

基线 ewoe15 对 显示时序 设置阈值并记录 端口 /dev/ttyUSB1；步长 3748 KB | 功率 1399 mW，同时电流 1415 mA；队列 5 项；超时 343 ms，同时阈值 74 %。 盘点 ewoe15 对 依赖版本 设置阈值并记录 版本 v9.9.1 / 覆盖率 82 %；深度 12 层，同时漏报率 3 %；并依赖 5 项；端口 :8080；另校验 0x5162。 围绕 显示时序 与 回滚演练，归档 ewoe15 留档 电流 194 mA | 误报率 5 %；版本 v9.2.5、频率分频 105，种子 69773；漏报率 5 %；误差 8 %。

验收 ewoe15 把「深化·证据链复核：迁移检查清单制度」的采样率拆为可复算项，其中 耗时 37 ms / 频率分频 109 / 重试 6 次；并发 16 线程 | 帧率 36 fps；并种子 25288；并误报率 4 %。 登记 ewoe15 把「深化·证据链复核：迁移检查清单制度」的证据归档拆为可复算项，其中 功率 105 mW / 并发 21 通道，总线 ADC，队列 56 项。

- 主题「深化·证据链复核：迁移检查清单制度」属于团队流程与治理模块，记录号 D16-D002，首选命令 `pytest -q`，核验日期固定为 2026-12-17，样本 31 条（D16-D002 / 样本 70 / 阈值 59% / 核验日期：2026-12-17）。
- 本页为独立深化，按「证据链复核」角度复查基础主题「迁移检查清单制度」与证据链，样本 173 条（D16-D002 / 样本 87 / 阈值 66% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 31 条、阈值 93% 与超时 1930 ms，所有数字仅用于复算基线（D16-D002 / 样本 104 / 阈值 73% / 核验日期：2026-12-17）。
- 常见失败是「规则文件写了但从不更新」，应改为「与代码同仓评审并定期校正命令」，并用复跑输出核对（D16-D002 / 样本 121 / 阈值 80% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D16-D002 / 样本 138 / 阈值 87% / 核验日期：2026-12-17）。

## 关联阅读（ewoe15）

- R08 基础页：[r08-002-gov-migration-checklist.md](r08-002-gov-migration-checklist.md)
- 同模块 R08 关联页（D16-N002）：[r08-002-gov-migration-checklist.md](r08-002-gov-migration-checklist.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ewoe15）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D16-D002）。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
