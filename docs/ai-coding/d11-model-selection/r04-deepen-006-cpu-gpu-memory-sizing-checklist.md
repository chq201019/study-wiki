---
title: "深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁"
description: "检查清单与验收门禁：围绕「CPU/GPU/内存容量估算：模拟前端 R04 实战」补充 运放/电桥模拟前端 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r04", "本地与云端模型选型", "深化", "analog-frontend"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d11-model-selection/r04-006-cpu-gpu-memory-sizing.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁

把「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。 本页记录 D11-deepen-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：深化：CPU/GPU/内存容量估算…（D11-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC（运放/电桥模拟前端） · 记录 D11-deepen-006 |
| 主题焦点 | 检查清单与验收门禁：围绕「CPU/GPU/内存容量估算：模拟前端 R04 实战」补充 运放/电桥模拟前端 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D11-deepen-006 |
| 关键参数/锚点 | 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益 100×，共模落在 ADC 输入范围，采样率 1…；记录 D11-deepen-006 · 记录 D11-deepen-006 |
| 寄存器/事实/环境 | STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节 · 记录 D11-deepen-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D11-deepen-006 |
| 验收指标 | 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数；证据可追溯到需求编号与官方手册章节（D11-deepen-006） · 记录 D11-deepen-006 |
| 适用版本/核验日期 | STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节；核验日期 2026-12-16（D11-deepen-006）；核验日期：2026-12-16 · 记录 D11-deepen-006 |

## 数据与来源事实（D11-deepen-006）

- **事实 1：** STM32G4 ADC 参考电压与 VDDA 共节点时，测量精度受 VDDA 噪声与漂移影响（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- **事实 2：** ESP32-S3 ADC oneshot 文档提供衰减档位与校准，适合电桥放大后的单端信号采样（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- **事实 3：** RP2040 ADC 输入范围 0–3.3 V 左右，超范围需外部衰减或限幅保护（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- **事实 4：** 电桥激励 3.3 V、增益 100× 时满量程差分输入约 33 mV（按 3.3 V 输出摆幅计算）（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- **事实 5：** RC 抗混叠截止频率可按采样率/10 取 100 Hz（采样 1 kSPS 场景）（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- **事实 6：** 两点标定用零点与满量程原始码计算增益与偏置，避免把未校准值当测量值（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- **事实 7：** 差分输入需保证共模电平在运放与 ADC 允许范围内，否则输出饱和（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- **事实 8：** 源阻抗与 ADC 采样保持时间匹配，必要时加缓冲运放降低驱动阻抗（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1721/4095、Vref 3300 mV 换算约 1386 mV；PWM 周期 2721 tick、占空比 219‰ 对应比较值 596（D11-deepen-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）

## 场景拆解与适用边界：深化：CPU/GPU/内存容量估算…（D11-deepen-006）

本页处理「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」中的具体环节——「检查清单与验收门禁：围绕「CPU/GPU/内存容量估算：模拟前端 R04 实战」补充 运放…」，所有建议都落到命令、表格、代码块或检查项上。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理 检查清单与验收门禁：围绕「CPU/GPU/内存容量估算：模拟前端 R04 实战」补充 运放…。若出现 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化，停止叠加补丁，回到最小复现并对照官方来源修正（cpu-gpu-memory-sizing-checklist）。

若本页 cpu-gpu-memory-sizing-checklist 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D11-deepen-006 中写明旧结论、新结论与复查日期。

## 方法要点（8 条）（D11-deepen-006）

1. **范围与完成定义。** 把「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。 记录 D11-deepen-006 的对象为 STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040…，范围为 运放/电桥模拟前端 的规格、实现、测试与验收证据（D11-deepen-006）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与 检查清单与验收门禁：围绕「CPU/GPU/内存容量估算：模拟前端 R04 实战」补充 运放… 直接相关的行号窗口。 本页输入标识 cpu-gpu-memory-sizing-checklist，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP… 核对复位值与写后读回（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）。 核验口径 D11-deepen-006：参数 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益…；手册依据 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）。 步骤记录 D11-deepen-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 OPAMP+ADC / ESP32-S3 ADC…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）。 通过标准（D11-deepen-006）：零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（运放/电桥模拟前端）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）。
6. **失败模式与纠偏。** 「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」的风险清单至少包含 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D11-deepen-006）：输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）。 边界记录（D11-deepen-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）。
8. **归档复查与迁移。** 把 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（运放/电桥模拟前端） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）。 复查安排（D11-deepen-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）。

### 模型容量测算与基准脚本（D11-deepen-006）

```bash
# R04 模型选型核验（D11-deepen-006）
# 1) 查看本机资源与已安装模型
nproc; free -h; nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv 2>/dev/null || true
ollama list 2>/dev/null || true
# 2) 固定任务集与上下文长度，记录 TTFT、tokens/s、峰值内存
idf.py set-target esp32s3 && idf.py build
# 3) 预算口径：评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-006）
# 4) 核对模型 ID、版本日期与官方价格页，避免使用已弃用模型
```

| 选型维度 | 本地/云端核对项 | 估算口径 | 证据（D11-deepen-006） |
| --- | --- | --- | --- |
| 内存/显存 | 权重 + KV cache + 运行时开销 | 参数量×量化位宽/8 + cache | 记录 D11-deepen-006 |
| 延迟 | TTFT 与 tokens/s | 固定 10 个任务重复 3 次 | 均值/最大值 |
| 成本 | GPU 小时或每百万 token | 按任务总输入输出折算 | 记录 D11-deepen-006 |
| 降级 | 云端失败切本地或小模型 | 阈值与回退顺序 | 演练记录 |

## 风险与证据矩阵：深化：CPU/GPU/内存容量估算…（D11-deepen-006）

| 检查维度 | 「深化：CPU/GPU/内存容量估算：模拟前端 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D11-deepen-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D11-deepen-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D11-deepen-006） |
| 风险样例 | 是否覆盖 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 | 反例、日志或测试用例 | 记录 D11-deepen-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D11-deepen-006 |

## 失败样例（D11-deepen-006）

1. **误区（D11-deepen-006）：** 在「深化：CPU/GPU/内存容量估算：模拟前端 R04…」中把「检查清单与验收门禁：围绕「CPU/GPU/内存容量估算：模拟前端 R04…」当口号，没有写成可执行验收标准（D11-deepen-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…，留档输出与未覆盖边界。
2. **误区（D11-deepen-006）：** 处理「深化：CPU/GPU/内存容量估算：模拟前端 R04…」时忽略 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 的触发条件，只按顺利路径测试（D11-deepen-006）；**纠正：** 为 D11-deepen-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D11-deepen-006）：** 撰写「深化：CPU/GPU/内存容量估算：模拟前端 R04…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D11-deepen-006）；**纠正：** 回到 D11-deepen-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D11-deepen-006）：** 推进「深化：CPU/GPU/内存容量估算：模拟前端 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D11-deepen-006）；**纠正：** 对 D11-deepen-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D11-deepen-006）：** 交付「深化：CPU/GPU/内存容量估算：模拟前端 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D11-deepen-006）；**纠正：** 为 D11-deepen-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D11-deepen-006）

- [ ] 已写明「深化：CPU/GPU/内存容量估算：模拟前端 R04…」的范围、禁止项与完成定义（D11-deepen-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- [ ] 已确认关键参数 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…… 与 STM32G4 OPAMP+ADC / ESP32-S3… 实际版本一致（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- [ ] 已为 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 准备失败注入或反例检查（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）

## 关联阅读（D11-deepen-006）

- R04 基础页：[r04-006-cpu-gpu-memory-sizing.md](r04-006-cpu-gpu-memory-sizing.md)
- 同模块关联：[r04-deepen-001-params-task-fit-failure.md](r04-deepen-001-params-task-fit-failure.md)
- 跨模块阅读 D14：[r04-001-fake-api.md](../d14-hallucination-verification/r04-001-fake-api.md)（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）

## 来源与核验日期（D11-deepen-006）

以下来源用于「深化：CPU/GPU/内存容量估算：模拟前端 R04…」口径核对（记录 D11-deepen-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-006）（补充：见「深化：CPU/GPU/内存容量估算：模拟前端 R04 实战——检查清单与验收门禁」）
