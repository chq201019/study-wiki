---
title: "编造命令与参数识别——面向ADC 采样校准的操作与验收"
description: "用 --help、官方文档与干跑验证命令参数；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 编造命令与参数识别——面向ADC 采样校准的操作与验收

把「编造命令与参数识别——面向ADC 采样校准的操作与验收」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D14-new-003：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

## 事实速查表：编造命令与参数识别——面向ADC…（D14-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D14-new-003 |
| 主题焦点 | 用 --help、官方文档与干跑验证命令参数；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D14-new-003 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D14-new-003 · 记录 D14-new-003 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D14-new-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D14-new-003 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D14-new-003） · 记录 D14-new-003 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D14-new-003 |

## 本页事实清单（D14-new-003）

- **事实 1：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- **事实 2：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- **事实 3：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- **事实 4：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- **事实 5：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- **事实 6：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- **事实 7：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- **事实 8：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 348/4095、Vref 3300 mV 换算约 280 mV；PWM 周期 1444 tick、占空比 539‰ 对应比较值 778（D14-new-003）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）

## 场景拆解与适用边界：编造命令与参数识别——面向ADC…（D14-new-003）

「编造命令与参数识别——面向ADC 采样校准的操作与验收」不假设读者已记住手册细节，因此把对象 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理用 --help、官方文档与干跑验证命令参数；结合 ADC 采样与校准（ESP32-S3…。若出现 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐，停止叠加补丁，回到最小复现并对照官方来源修正（fake-command）。

若本页 fake-command 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 ESP-IDF ESP32-S3 ADC oneshot 文档核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D14-new-003 中写明旧结论、新结论与复查日期。

## 实践要点速览（D14-new-003）

1. **范围与完成定义。** 在「编造命令与参数识别——面向ADC 采样校准的操作与验收」开始前固定范围：对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收以「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」为唯一完成定义，超出部分记录到后续清单。记录 D14-new-003 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准的规格、实现、测试与验收证据（D14-new-003）。
2. **输入证据与上下文。** 上下文从 ESP-IDF ESP32-S3 ADC oneshot 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与用 --help、官方文档与干跑验证命令参数；结合 ADC 采样与校准（ESP32-S3… 直接相关的行号窗口。本页输入标识 fake-command，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「编造命令与参数识别——面向ADC 采样校准的操作与验收」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D14-new-003：参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 落地「编造命令与参数识别——面向ADC 采样校准的操作与验收」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D14-new-003：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）。通过标准（D14-new-003）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）。
6. **失败模式与纠偏。** 「编造命令与参数识别——面向ADC 采样校准的操作与验收」的风险清单至少包含 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D14-new-003）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）。边界记录（D14-new-003）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）。复查安排（D14-new-003）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）。

### 事实核验记录与验证阶梯（D14-new-003）

```yaml
#  事实核验记录（D14-new-003）
claim: "用 --help、官方文档与干跑验证命令参数；结合 ADC 采样与校准（ESP32-S3 ADC1 /…"
sources:
  - name: "ESP-IDF ESP32-S3 ADC oneshot 文档"
    verified_at: "2026-12-16"
    version_section: "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC…"
checks:
  - level: L1_compile
    action: "本地编译/静态检查"
    evidence: "退出码与告警摘要"
  - level: L2_test
    command: "idf.py set-target esp32s3 && idf.py build"
    expected: "输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…"
  - level: L3_host_model
    action: "主机模型/协议模拟验证"
    note: "未上板不得写成上板通过"
  - level: L4_board
    action: "目标板波形/寄存器读回"
    note: "高风险寄存器与电气项必须人工签字"
human_review: "待上板/待手册核对项单独列出"
```

| 核验阶梯 | 适用事实 | 证据 | 结论（D14-new-003） |
| --- | --- | --- | --- |
| L1 编译 | API/类型/签名 | 编译器退出码 | 记录 D14-new-003 |
| L2 测试 | 行为与边界 | 测试计数与日志 | 通过/驳回 |
| L3 主机模型 | 协议/状态机 | 可复现实验记录 | 不等于上板 |
| L4 上板 | 时序/电气/寄存器 | 波形与读回 | 需人工签字 |

## 证据与判定表：编造命令与参数识别——面向ADC…（D14-new-003）

| 检查维度 | 「编造命令与参数识别——面向ADC 采样校准的操作与验收」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D14-new-003） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D14-new-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D14-new-003） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D14-new-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D14-new-003 |

## 失败样例（D14-new-003）

1. **误区（D14-new-003）：** 在「编造命令与参数识别——面向ADC 采样校准的操作与验收」中把「用 --help、官方文档与干跑验证命令参数；结合 ADC 采样与校准…」当口号，没有写成可执行验收标准（D14-new-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D14-new-003）：** 处理「编造命令与参数识别——面向ADC 采样校准的操作与验收」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D14-new-003）；**纠正：** 为 D14-new-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D14-new-003）：** 撰写「编造命令与参数识别——面向ADC 采样校准的操作与验收」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D14-new-003）；**纠正：** 回到 D14-new-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D14-new-003）：** 推进「编造命令与参数识别——面向ADC 采样校准的操作与验收」时放任范围扩张、密钥进入上下文或无关文件被改写（D14-new-003）；**纠正：** 对 D14-new-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D14-new-003）：** 交付「编造命令与参数识别——面向ADC 采样校准的操作与验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（D14-new-003）；**纠正：** 为 D14-new-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D14-new-003）

- [ ] 已写明「编造命令与参数识别——面向ADC 采样校准的操作与验收」的范围、禁止项与完成定义（D14-new-003）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档的版本/章节并记录核验日期 2026-12-16（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- [ ] 已确认关键参数模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）

## 相关页面（D14-new-003）

- 配套深化页：[r04-deepen-003-fake-command-team.md](r04-deepen-003-fake-command-team.md)
- 同模块关联：[r04-007-citation-uncertainty.md](r04-007-citation-uncertainty.md)
- 跨模块阅读 D17：[r04-001-adc-scale.md](../d17-case-studies/r04-001-adc-scale.md)（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）

## 来源与核验日期（D14-new-003）

以下来源用于「编造命令与参数识别——面向ADC 采样校准的操作与验收」口径核对（记录 D14-new-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-003）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-003）（补充：见「编造命令与参数识别——面向ADC 采样校准的操作与验收」）

---

**上一篇**：[过流/过温保护状态机场景下的编造寄存器地址与位域识别](./r04-002-fake-register.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：官方文档交叉核对流程（电池充电）](./r04-004-doc-cross-check.md)
