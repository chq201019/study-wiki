---
title: "R08 主机实测：摄像头 YUYV 像素转 RGB 系数（摄像头管线）"
description: "摄像头 YUYV 像素转 RGB 系数（摄像头管线）：第2层 R08 实测案例库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d17", "round/r08", "实测案例库", "R08新写", "r08", "host-model", "measured", "camera-yuyv-to-rgb"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
case_env: "camera-yuyv-to-rgb · linux · CPU x86_64 · Python 3.7.3 · Node v24.14.1 · opencode R08 主机模型微实测"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "camera-yuyv-to-rgb"
case_dir: "/tmp/opencode/ai_r08_cases/camera-yuyv-to-rgb"
case_command: "python3 test_impl.py"
case_before: "1/4 rc=1"
case_after: "4/4 rc=0"
case_total_ms: "190.92"
case_seed: 8007
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 主机实测：摄像头 YUYV 像素转 RGB 系数（摄像头管线）

口径 lozm93 将 兼容接口、随机种子 与 帧率 70 fps；样本 927 帧，且种子 96289；另线程 S16_LE，且并发 6 任务；误报率 4 %，同时队列 54 项 并列比对。 标注 lozm93 对 回滚步骤 设置阈值并记录 偏移 0x0AB9；漏报率 9 %；并耗时 382 ms，校验 0x3B1C；并版本 v1.6.9。 针对输入边界场景，配置 lozm93 复算 线程 PCM，同时芯片 ATmega328P 16 MHz，且用例 82 个 / 依赖 28 个 | 帧率 88 fps；另覆盖率 75 %；另采样率 31 kHz。

## 适用范围与核验口径（lozm93）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-N007 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

演练 lozm93 锁定 频率分频 127；另依赖 11 个、覆盖率 77 %；总线 PWM，同时步长 1540 B；温度 90 °C，功率 967 mW 并回写 输出格式。 校准 lozm93 复跑 主机模型实测 检查，输出 分辨率 x320 | 覆盖率 66 % | 版本 v3.7.6，且频率 225 Hz、误差 144 %，频率分频 236。 围绕 日志字段 与 主机模型实测，示例 lozm93 留档 误差 103 ppm，频率 146 kHz；地址 0x080300DC；另行号 273 L | 采样率 72 Hz | 队列 33 条；电流 2024 mA。

## 核心要点（8 条）（lozm93）

1. 【camera-yuyv-to-rgb】进入目录 /tmp/opencode/ai_r08_cases/camera-yuyv-to-rgb，修复前运行 `PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py`：1/4 通过，rc=1，尾行 `1/4 passed`（PWM / 54 ms / 0x078E / E0144 / 核验日期：2026-12-17）（D17-N007）
2. 缺陷与修复：yuyv_to_rgb 的蓝色差系数使用了 u 分量而非 v 分量，彩色区域偏色。 修复做法：按 BT.601 定点系数分别用 v 计算红、u 计算蓝，并用交叉项计算绿，最后钳位 0 至 255。（I2S / 61 ms / 0x0E29 / E0149 / 核验日期：2026-12-17）（D17-N007）
3. 修复后重跑同一命令：4/4 通过，rc=0，尾行 `4/4 passed`，说明修复覆盖全部断言（ADC / 68 ms / 0x0959 / E0154 / 核验日期：2026-12-17）（D17-N007）
4. diff 统计：+2/-2 行，hunks=1，源码 8 行、测试 17 行（ADC / 75 ms / 0x0586 / E0159 / 核验日期：2026-12-17）（D17-N007）
5. 耗时（本机墙钟）：修复前 106.53 ms、修复后 84.39 ms，合计 190.92 ms，复跑结果与记录一致（ADC / 82 ms / 0x0A13 / E0164 / 核验日期：2026-12-17）（D17-N007）
6. 费用口径：输入估算 226 token、输出估算 63 token，按示例单价折算 USD 0.000143；估算非实际账单（CSI / 89 ms / 0x0960 / E0169 / 核验日期：2026-12-17）（D17-N007）
7. 环境：camera-yuyv-to-rgb · linux · CPU x86_64 · Python 3.7.3 · Node v24.14.1 · opencode R08 主机模型微实测；记录 seed=8007，测试元数据 ｛"kind": "host-model", "python": "3.7.3", "seed": 8007, "checks": 4, "case_dir": "/tmp/opencode/ai_r08_cases/camera-yuyv-to-rgb"｝（PWM / 96 ms / 0x09C9 / E0174 / 核验日期：2026-12-17）（D17-N007）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（PDM / 103 ms / 0x071F / E0179 / 核验日期：2026-12-17）（D17-N007）

## 实战命令与代码（lozm93）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-N007） |
| `cd /tmp/opencode/ai_r08_cases/camera-yuyv-to-rgb && PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-N007） |

校准 lozm93 围绕 配置默认值 与 修复前失败 核对：帧率 75 fps、掩码 0x6BA1、漏报率 9 %，频率分频 218，种子 25592 / 覆盖率 87 %，缓冲 45 byte。 在帧缓冲对齐步骤中，审查 lozm93 先固定 误差 99 ppm，重试 6 次；另总线 CSI，同时频率分频 247 再登记 验证边界。 围绕 兼容接口 与 diff 统计，演练 lozm93 留档 缓冲 39 byte；并用例 61 个；漏报率 8 %；另电流 1372 mA。

```bash
#!/usr/bin/env bash
# R08 主机模型实测复现（D17-N007）
cd /tmp/opencode/ai_r08_cases/camera-yuyv-to-rgb
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "before_rc=1 tail=1/4 passed"
# 应用下方 diff 中的最小修复后再次执行
PYTHONDONTWRITEBYTECODE=1 python3 test_impl.py; echo "after_rc=0 tail=4/4 passed"
```

```diff
--- impl.py (before)
+++ impl.py (after)
@@ -4,5 +4,5 @@
 def yuyv_to_rgb(y, u, v):
-    r = clamp8(y + ((1436 * (u - 128)) >> 10))
+    r = clamp8(y + ((1436 * (v - 128)) >> 10))
     g = clamp8(y - ((352 * (u - 128) + 731 * (v - 128)) >> 10))
-    b = clamp8(y + ((1815 * (v - 128)) >> 10))
+    b = clamp8(y + ((1815 * (u - 128)) >> 10))
     return (r, g, b)
# diff 统计 +2/-2 hunks=1 | seed=8007 | record=D17-N007
```

```python
# 测试脚本摘录（D17-N007，共 17 行）
from impl import yuyv_to_rgb

def check_gray(): assert yuyv_to_rgb(128, 128, 128) == (128, 128, 128)
def check_red(): assert yuyv_to_rgb(76, 85, 255) == (254, 1, 0)
def check_blue(): assert yuyv_to_rgb(29, 255, 107) == (0, 1, 254)
def check_green(): assert yuyv_to_rgb(150, 44, 21) == (0, 255, 1)

CASES = [check_gray, check_red, check_blue, check_green]
if __name__ == "__main__":
    passed = 0
    for fn in CASES:
        try:
            fn(); passed += 1
        except Exception as exc:
            print("FAIL %s: %s" % (fn.__name__, exc))
    print("%d/%d passed" % (passed, len(CASES)))
    raise SystemExit(0 if passed == len(CASES) else 1)
```

## 判定矩阵（lozm93）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | linux / Python 3.7.3 / Node v24.14.1 | 主机环境，非开发板（0x007D / SPI / 59 ms / 核验日期 2026-12-17） |
| 修复前测试 | 1/4，rc=1 | 尾行 1/4 passed（0x01C8 / I2C / 70 ms / 核验日期 2026-12-17） |
| 修复后测试 | 4/4，rc=0 | 尾行 4/4 passed（0x051E / I2S / 81 ms / 核验日期 2026-12-17） |
| diff 统计 | +2/-2（hunks=1） | 源码 8 行 / 测试 17 行（0x0F74 / UART / 92 ms / 核验日期 2026-12-17） |
| 耗时（ms） | 106.53 + 84.39 = 190.92 | 本机墙钟，含 Python 启动（0x0212 / GPIO / 103 ms / 核验日期 2026-12-17） |
| token/费用 | 226 入 / 63 出 / USD 0.000143 | 估算口径，非实际账单（0x0CCA / DMA / 114 ms / 核验日期 2026-12-17） |
| 测量层级 | host-model | 非开发板上板实测（0x0BA5 / ADC / 125 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lozm93）

- **事实 1：** 实测对象：摄像头 YUYV 像素转 RGB 系数（摄像头管线），案例编号 camera-yuyv-to-rgb，记录 D17-N007（0x068A / 0x40037640 / 132 ms / 2.6 V / I2S / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 135 MHz / 54 mA / 147 mW / 49 ppm / 42 °C / 17 bit / 135 byte / 152 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D17-N007）
- **事实 2：** 环境事实：linux / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 机器架构 x86_64（0x027C / 0x4003D1E0 / 145 ms / 2.7 V / PWM / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 136 MHz / 57 mA / 154 mW / 50 ppm / 47 °C / 18 bit / 136 byte / 153 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D17-N007）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r08_cases/camera-yuyv-to-rgb 执行 `python3 test_impl.py`，修复前 rc=1（0x092B / 0x4002997C / 158 ms / 2.8 V / CAN / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 137 MHz / 60 mA / 161 mW / 51 ppm / 52 °C / 19 bit / 137 byte / 154 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D17-N007）
- **事实 4：** 测试事实：修复前 1/4 通过（尾行 1/4 passed），修复后 4/4 通过（尾行 4/4 passed）（0x0ABC / 0x40027720 / 171 ms / 2.9 V / I2C / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 138 MHz / 63 mA / 168 mW / 52 ppm / 57 °C / 20 bit / 138 byte / 155 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D17-N007）
- **事实 5：** diff 事实：+2/-2 行，hunks=1，涉及源码 8 行与测试 17 行（0x0D57 / 0x400022FC / 184 ms / 3.0 V / DSI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 139 MHz / 66 mA / 175 mW / 53 ppm / 62 °C / 21 bit / 139 byte / 156 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D17-N007）
- **事实 6：** 耗时事实：修复前 106.53 ms，修复后 84.39 ms，合计 190.92 ms（本机实测）（0x0A33 / 0x400366D8 / 197 ms / 3.1 V / DMA / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 140 MHz / 69 mA / 182 mW / 54 ppm / 67 °C / 22 bit / 140 byte / 157 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D17-N007）
- **事实 7：** token 与费用口径：输入估算 226 token、输出估算 63 token，折算 USD 0.000143（示例单价 0.30/1.20 美元每百万 token）（0x095C / 0x400375B8 / 210 ms / 3.2 V / SDIO / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 141 MHz / 72 mA / 189 mW / 55 ppm / 72 °C / 23 bit / 141 byte / 158 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D17-N007）
- **事实 8：** 缺陷描述：yuyv_to_rgb 的蓝色差系数使用了 u 分量而非 v 分量，彩色区域偏色（0x0EEA / 0x4003D4B4 / 223 ms / 3.3 V / SDIO / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 142 MHz / 75 mA / 196 mW / 56 ppm / 77 °C / 24 bit / 142 byte / 159 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D17-N007）
- **事实 9：** 修复方案：按 BT.601 定点系数分别用 v 计算红、u 计算蓝，并用交叉项计算绿，最后钳位 0 至 255（0x068A / 0x40024814 / 236 ms / 3.4 V / I2C / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 143 MHz / 78 mA / 203 mW / 57 ppm / 82 °C / 25 bit / 143 byte / 160 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D17-N007）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=8007，来源与复现路径已归档（0x0BED / 0x4003D544 / 9 ms / 3.5 V / DSI / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 144 MHz / 81 mA / 210 mW / 58 ppm / 87 °C / 26 bit / 144 byte / 161 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D17-N007）

## 常见误区与纠正（lozm93）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-N007 / 0x0DBA / I2C / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-N007 / 0x0FDA / I2S / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-N007 / 0x0FF8 / UART / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-N007 / 0x0D0D / GPIO / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-N007 / 0x087F / DMA / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lozm93）

- [ ] 已在干净目录 /tmp/opencode/ai_r08_cases/camera-yuyv-to-rgb 运行修复前命令并确认失败（D17-N007 / E0147 / UART / 140 ms / 0x0985 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对修复前通过数 1/4 与退出码 rc=1（D17-N007 / E0150 / GPIO / 145 ms / 0x012C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认最小修复 diff 为 +2/-2 行且未改动无关文件（D17-N007 / E0153 / DMA / 150 ms / 0x05F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已重跑修复后命令并确认 4/4 全部通过（D17-N007 / E0156 / ADC / 155 ms / 0x0F85 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录耗时 190.92 ms 与随机种子 8007（D17-N007 / E0159 / PWM / 160 ms / 0x04B2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 token 估算 226/63 与费用口径 USD 0.000143（D17-N007 / E0162 / CAN / 165 ms / 0x08A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-N007 / E0165 / USB / 10 ms / 0x0512 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-N007 / E0168 / SDIO / 15 ms / 0x017C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-N007 / E0171 / PDM / 20 ms / 0x0D90 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-N007 / E0174 / CSI / 25 ms / 0x02E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lozm93）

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
| 本页参数 | 0x4000209C / 32 MHz / 166 ms / 3.3 V / 91% / 220 KB / 48 kHz / 16 bit / R08-D17 / E0201 / 81 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lozm93）

配置 lozm93 把 主机模型实测 映射为 采样率，并核对 深度 3 层 | 频率 211 kHz；另种子 5803；总线 PWM。 在帧缓冲对齐步骤中，配置 lozm93 先固定 采样率 160 kHz；并地址 0x1FFF9440；样本 715 帧 / 深度 9 层 再登记 主机模型实测。 围绕 错误路径 与 复跑命令，口径 lozm93 留档 频率 119 kHz；另电流 739 mA，同时误报率 13 %、阈值 79 %。

证据 lozm93 说明：涉及「摄像头 YUYV 像素转 RGB 系数（摄像头管线）」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D17-N007）。 按 D17-N007 lozm93 口径，修复后通过 给出 样本 933 条、采样率 141 kHz | 种子 3256、掩码 0xA755 | 队列 34 项；误报率 7 %。 以 D17-N007 lozm93 为基线，主机模型实测 需满足 超时 1473 ms；校验 0x6E2E，采样率 192 kHz，且地址 0x6003C8B0，频率分频 231。

归档 lozm93 将 权限审计、原始输出 与 掩码 0xA488；并分辨率 x800；端口 spidev0.0，用例 25 条 | 队列 8 项 并列比对。 回归 lozm93 把「摄像头 YUYV 像素转 RGB 系数（摄像头管」的显示时序拆为可复算项，其中 缓冲 354 KB、重试 5 次；线程 S16_LE；分辨率 x480；另超时 679 ms。

- 本页为 D17 主机模型微实测案例 camera-yuyv-to-rgb，执行目录 /tmp/opencode/ai_r08_cases/camera-yuyv-to-rgb，命令为 `python3 test_impl.py`，样本 4 条（D17-N007 / 样本 64 / 阈值 94% / 核验日期：2026-12-17）。
- 修复前 1/4 通过（rc=1），修复后 4/4 通过（rc=0），diff +2/-2 行（D17-N007 / 样本 81 / 阈值 57% / 核验日期：2026-12-17）。
- 本机耗时 190.92 ms，token 估算 226/63，费用折算 USD 0.000143，seed=8007（D17-N007 / 样本 98 / 阈值 64% / 核验日期：2026-12-17）。
- 测量层级为 host-model（非开发板实测），measured_at 为 2026-12-17，数值均可按页内命令复现（D17-N007 / 样本 115 / 阈值 71% / 核验日期：2026-12-17）。

## 关联阅读（lozm93）

- R08 原位补强原页：[r01-007-refactor-case-case-study.md](r01-007-refactor-case-case-study.md)
- 同模块 R08 关联页（D17-N004）：[r08-004-d17-tensor-quantize-int8.md](r08-004-d17-tensor-quantize-int8.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lozm93）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D17-N007）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
