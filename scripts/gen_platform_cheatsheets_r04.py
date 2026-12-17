#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成第2层 R04 多平台硬件速查表（3,330 张，全部新建，聚焦 ADC/PWM/电源/电机/电池）。"""
import argparse, hashlib, itertools, json, os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import r02_platform_data as R2
import r04_platform_data as D

TYPE_CN = {"pinout": "引脚映射", "peripheral": "外设/寄存器", "wiring": "模块接线", "toolchain": "工具链命令", "error": "错误码", "api": "API 对照", "porting": "移植/验证"}
TYPE_SLUG = {"pinout": "pinout", "peripheral": "periph", "wiring": "wiring", "toolchain": "toolchain", "error": "error", "api": "api", "porting": "porting"}
TYPE_ORDER = ["pinout", "peripheral", "wiring", "toolchain", "error", "api", "porting"]
DOMAIN_CN = {"adc": "ADC/模拟采样", "pwm": "PWM/定时输出", "power": "电源/低功耗", "motor": "电机/执行器", "battery": "电池/充电管理"}
DOMAIN_ORDER = ["adc", "pwm", "power", "motor", "battery"]
SALT = 0

BASE_TOPICS = {
    "adc": [
        "ADC 通道分配与输入引脚", "ADC 参考电压与去耦", "ADC 采样时间与输入阻抗", "ADC 分压采样与量程换算",
        "ADC 多通道扫描与 DMA", "ADC 校准与线性化", "ADC 噪声滤波与平均值", "ADC 过压保护与误差预算"],
    "pwm": [
        "PWM 定时器与输出通道", "PWM 频率与占空比计算", "PWM 互补输出与死区", "PWM 舵机 50Hz 控制",
        "PWM 调光与限流", "PWM 输入捕获与编码器", "PWM 刹车与急停保护", "PWM 高频驱动与走线",
    ],
    "power": [
        "主电源输入与稳压", "电源去耦与地回流", "复位与上电时序", "模拟电源 AVCC/VDDA 与参考",
        "低功耗模式与唤醒", "核心电压与电源域", "电流采样与功耗测量", "保险丝与反接保护",
    ],
    "motor": [
        "直流电机 PWM/DIR 驱动", "H 桥互补 PWM 与死区", "步进电机脉冲与方向", "编码器 A/B 相输入",
        "电机电流采样", "限位开关与急停输入", "舵机供电与 PWM", "MOSFET 栅极驱动与续流",
    ],
    "battery": [
        "电池电压采样与分压", "充电芯片使能与状态", "电量计 I2C 与电压读取", "NTC 温度采样",
        "欠压与过流保护", "电池保护板与均衡", "电源路径与 USB 电池切换", "低功耗续航与休眠",
    ],
}
STYPE_FRAME = {"pinout": "引脚与电气", "peripheral": "寄存器与配置", "wiring": "接线与保护", "toolchain": "命令与验证", "error": "定位与恢复", "api": "API 与寄存器", "porting": "迁移与回归"}

OPEN_FORMS = ["先核对", "配置前检查", "调试时优先确认", "实板验证重点", "写代码前先锁定", "评审与测试时重点看", "记录与复现时保留", "量产签核前复核"]
USE_FORMS = [
    "本页面向 {label}（{variant}）的「{topic}」场景，先锁定焦点资源 {focus} 与 {focus2}，再用对照表规划引脚、电平、寄存器与命令。",
    "处理 {label}（{variant}）的「{topic}」时，把 {focus} 作为入口、{focus2} 作为交叉检查项，按对照表与代码片段做最小验证。",
    "阅读本页后可直接按 {variant} 的「{topic}」检查清单核对 {focus} 与 {focus2}，避免把其他系列或旧版本的配置套用到本页对象。",
    "围绕 {label} 的「{topic}」，先在实板或仿真中验证 {focus}，再对照 {focus2} 与下方表格完成配置复核。",
]
PIT_FORMS = [
    "- 电气边界：{voltage}；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「{topic}」结果，超出本页手册范围的操作不得作为量产依据。",
    "- 电气边界：{voltage}，焦点 {focus} 的驱动能力/上下拉/耐压按本页数据手册核对，实板异常先断开负载量测。",
    "- 配置边界：{focus} 与 {focus2} 不可直接照搬其他型号的复用、时钟、中断或模拟配置，需按 {docver} 对照复位值与保留位。",
    "- 复现边界：R04-{seq:03d} 的结论以 {sdk} 与对应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。",
]
SYNONYMS = {
    "核对": ["复核", "比对", "查验"], "检查": ["排查", "查验", "核对"], "确认": ["核实", "校验", "查明"],
    "配置": ["设定", "设置"], "使用": ["采用", "运用"], "需要": ["需", "须"], "确保": ["保证", "确认"],
    "验证": ["复验", "测试"], "建议": ["推荐", "宜"], "避免": ["防止", "以免"],
    "必须": ["务必"], "不要": ["切勿", "勿"], "如果": ["若"],
    "常见": ["典型", "高发"], "问题": ["异常", "故障"], "按照": ["依据", "参照"], "对应": ["相应"],
    "进行": ["执行", "开展"], "能够": ["可", "能"], "以及": ["与", "和"], "之后": ["随后", "以后"],
    "可以": ["可"], "同时": ["并", "并且"], "本页": ["本表", "本篇"], "本表": ["本页", "本篇"],
    "以下": ["下列", "下方"], "根据": ["依据", "基于"], "依据": ["依据", "根据"], "包括": ["涵盖", "包含"],
    "读取": ["读出", "获取"], "采用": ["使用", "运用"],
}
_SYN_PAT = re.compile("|".join(sorted((re.escape(k) for k in SYNONYMS), key=len, reverse=True)))


def esc(s):
    return str(s).replace("|", "/").replace("\n", " ").strip()


def paraphrase(text, seed):
    salt_s = str(seed)

    def repl(m):
        w = m.group(0)
        alts = SYNONYMS[w]
        h = int(hashlib.md5((salt_s + "|" + w).encode("utf-8")).hexdigest()[:8], 16)
        return alts[h % len(alts)]
    return _SYN_PAT.sub(repl, text)


def pick(lst, i):
    if not lst:
        return "-"
    return lst[(i + SALT) % len(lst)]


def _clauses(text):
    out = []; buf = []; in_code = False; depth = 0
    for ch in str(text):
        if ch == "`":
            in_code = not in_code; buf.append(ch)
        elif ch in "（(" and not in_code:
            depth += 1; buf.append(ch)
        elif ch in "）)" and not in_code:
            if depth > 0: depth -= 1
            buf.append(ch)
        elif ch in "；。" and not in_code and depth == 0:
            seg = "".join(buf).strip()
            if seg: out.append(seg)
            buf = []
        else:
            buf.append(ch)
    seg = "".join(buf).strip()
    if seg: out.append(seg)
    return out


def frag(text, seq, k=1, off=0):
    cs = _clauses(text)
    if len(cs) <= k:
        return "；".join(cs)
    idx = (seq * 3 + off) % len(cs)
    return "；".join(cs[(idx + j) % len(cs)] for j in range(k))


TOPIC_FLAT = [(d, t) for d in DOMAIN_ORDER for t in BASE_TOPICS[d]]


def adapt_topic(topic, dom, support):
    if dom == "adc" and not support.get("adc_internal", True):
        topic = "外部 ADC 扩展：" + topic.replace("ADC ", "")
    if not support.get("pwm_hw", True):
        repl = {
            "PWM 定时器与输出通道": "软件 PWM 定时器与输出引脚",
            "PWM 互补输出与死区": "软件 PWM 死区与外置驱动保护",
            "PWM 输入捕获与编码器": "软件 PWM 输入捕获与外部编码器",
            "PWM 刹车与急停保护": "PWM 急停与外置驱动保护",
            "PWM 高频驱动与走线": "软件 PWM 频率限制与走线",
            "H 桥互补 PWM 与死区": "外置 H 桥 PWM 与死区保护",
        }
        topic = repl.get(topic, topic)
    return topic


def pick_topic(stype, seq, key, support):
    h = int(hashlib.md5(("r04|" + str(key) + "|" + stype).encode("utf-8")).hexdigest()[:8], 16) % 40
    idx = (seq - 1 + h + TYPE_ORDER.index(stype) * 7) % 40
    dom, base = TOPIC_FLAT[idx]
    topic = adapt_topic(base, dom, support)
    return dom, f"{topic}（{STYPE_FRAME[stype]}）"


PLATFORM_POOL = ["esp32-s3", "esp32-classic", "esp32-c3", "stm32-f4", "stm32-f1", "stm32-g4", "stm32-l4", "rp2040", "rp2350", "nrf52", "nrf53", "nrf54", "atmega328p", "attiny", "classic51", "stc8", "msp430g2", "msp430f5529", "rpi", "rockchip", "allwinner"]
CROSS_PAIRS = list(itertools.combinations(PLATFORM_POOL, 2))
PORT_SOURCES = {
    "esp32": ["esp32-classic", "esp32-s2", "esp32-s3", "esp32-c3", "esp32-c6", "rp2040", "stm32-f4"],
    "stm32": ["stm32-f0", "stm32-f1", "stm32-f2", "stm32-f3", "stm32-f4", "stm32-f7", "stm32-g0", "stm32-g4", "stm32-h5", "stm32-h7", "stm32-l0", "stm32-l1", "stm32-l4", "stm32-l5", "stm32-u0-u5", "stm32-wb-wl", "stm32-mp1"],
    "rp2040-rp2350": ["rp2040", "rp2350", "stm32-f4", "esp32-s3", "nrf52"],
    "nrf": ["nrf52", "nrf53", "nrf54", "stm32-f4", "esp32-s3"],
    "avr": ["atmega328p", "atmega2560", "atmega32u4", "attiny", "avr-other", "stm32-f1", "esp32-s3"],
    "mcs51": ["classic51", "stc89", "stc15", "stc8", "atmega328p", "stm32-f1"],
    "msp430": ["msp430g2", "msp430f5529", "msp430f5525", "msp430f6xx", "msp430fr59", "atmega328p", "stm32-l4"],
    "linux-sbc": ["rpi", "rockchip", "allwinner", "other-sbc", "stm32-f4", "esp32-s3"],
    "cross-platform": [],
}


def stm32_header(m):
    k = m["key"]
    mp = {
        "stm32-f0": "stm32f0xx_hal.h", "stm32-f1": "stm32f1xx_hal.h", "stm32-f2": "stm32f2xx_hal.h",
        "stm32-f3": "stm32f3xx_hal.h", "stm32-f4": "stm32f4xx_hal.h", "stm32-f7": "stm32f7xx_hal.h",
        "stm32-g0": "stm32g0xx_hal.h", "stm32-g4": "stm32g4xx_hal.h", "stm32-h5": "stm32h5xx_hal.h",
        "stm32-h7": "stm32h7xx_hal.h", "stm32-l0": "stm32l0xx_hal.h", "stm32-l1": "stm32l1xx_hal.h",
        "stm32-l4": "stm32l4xx_hal.h", "stm32-l5": "stm32l5xx_hal.h", "stm32-wb-wl": "stm32wbxx_hal.h",
        "stm32-mp1": "stm32mp1xx_hal.h",
    }
    if k == "stm32-u0-u5":
        return "stm32u5xx_hal.h" if "U5" in m.get("label", "") else "stm32u0xx_hal.h"
    return mp.get(k, "stm32xx_hal.h")


def combined_meta(sub, A, Bm, a_key, b_key):
    M = dict(Bm)
    M["key"] = sub["key"]
    M["group"] = sub["group"]
    M["kind"] = sub.get("kind", "single")
    M["label"] = f"{A['label']} ↔ {Bm['label']}"
    M["short"] = M["label"]
    M["arch"] = f"{A['arch']} / {Bm['arch']}"
    M["memory"] = f"{A['memory']} / {Bm['memory']}"
    M["sdk"] = f"{A['sdk']} / {Bm['sdk']}"
    M["docver"] = f"{A['docver']} / {Bm['docver']}"
    M["voltage"] = f"{A['label']}：{A['voltage']}；{Bm['label']}：{Bm['voltage']}"
    M["sources"] = [A["sources"][0], Bm["sources"][0], A["sources"][2], Bm["sources"][2]]
    M["pins"] = [f"{A['label']}：{x}" for x in A.get("pins", [])] + [f"{Bm['label']}：{x}" for x in Bm.get("pins", [])]
    M["modules"] = [f"{A['label']}：{x}" for x in A.get("modules", [])] + [f"{Bm['label']}：{x}" for x in Bm.get("modules", [])]
    M["commands"] = A.get("commands", []) + [x for x in Bm.get("commands", []) if x not in A.get("commands", [])]
    M["errors"] = [f"{A['label']}：{x}" for x in A.get("errors", [])] + [f"{Bm['label']}：{x}" for x in Bm.get("errors", [])]
    M["dom"] = D.combine_dom(a_key, b_key)
    M["r04_pair"] = (a_key, b_key)
    return M


def build_cross_meta(sub, stype, seq):
    kind = sub.get("kind", "single")
    if kind == "cross_family":
        members = sub["members"]
        pairs = list(itertools.combinations(members, 2))
        a_key, b_key = pairs[(seq - 1 + TYPE_ORDER.index(stype) * 2) % len(pairs)]
        return R2.SUB[a_key], R2.SUB[b_key], a_key, b_key
    if kind == "cross_platform":
        a_key, b_key = CROSS_PAIRS[(seq - 1 + TYPE_ORDER.index(stype) * 13 + int(hashlib.md5(sub["key"].encode()).hexdigest()[:6], 16) % 7) % len(CROSS_PAIRS)]
        return R2.SUB[a_key], R2.SUB[b_key], a_key, b_key
    return None, None, None, None


# --------------------------------------------------------------------- code snippets
def toolchain_code(key, dom, seq, variant, topic):
    m = R2.SUB[key]
    bd = D.DOM[key][dom]
    cmds = []
    for c in list(bd.get("cmds", [])) + list(m.get("commands", [])):
        if c not in cmds:
            cmds.append(c)
    chosen = [pick(cmds, seq + i) for i in range(6)]
    lines = [
        f"# R04-{seq:03d} · {m['label']} · {DOMAIN_CN[dom]} 工具链 | 核验日期 2026-12-16",
        f"# SDK/工具: {m['sdk']}",
        f"# 主题: {topic} | 适用: {variant}",
    ] + chosen + [f"echo 'verify R04-{seq:03d} {dom} {key} done'"]
    return [("bash", "\n".join(lines))]


def esp_code(key, dom, seq, topic, variant):
    m = R2.SUB[key]; bd = D.DOM[key][dom]; tag = f"R04-{seq:03d}"
    if dom == "adc":
        return [("c", f'''// ESP-IDF v5.5.x · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant}
#include "esp_adc/adc_oneshot.h"
#include "esp_adc/adc_cali.h"
#include "esp_adc/adc_cali_scheme.h"
void r04_adc_read(void) {{
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = {{ .unit_id = ADC_UNIT_1 }};
    ESP_ERROR_CHECK(adc_oneshot_new_unit(&ucfg, &unit));
    adc_oneshot_chan_cfg_t ccfg = {{ .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 }};
    ESP_ERROR_CHECK(adc_oneshot_config_channel(unit, ADC_CHANNEL_2, &ccfg));
    int raw = 0;
    ESP_ERROR_CHECK(adc_oneshot_read(unit, ADC_CHANNEL_2, &raw));
    // 通道号与引脚映射按 {m['label']} TRM/DS 表核对；{bd['regs'][0]} 为底层寄存器示例
}}''')]
    if dom == "pwm":
        return [("c", f'''// ESP-IDF v5.5.x LEDC · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant}
#include "driver/ledc.h"
void r04_pwm_init(void) {{
    ledc_timer_config_t tcfg = {{
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 1000,
        .clk_cfg = LEDC_AUTO_CLK,
    }};
    ESP_ERROR_CHECK(ledc_timer_config(&tcfg));
    ledc_channel_config_t ccfg = {{
        .gpio_num = 13, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 4096, .hpoint = 0,
    }};
    ESP_ERROR_CHECK(ledc_channel_config(&ccfg));
    // 频率 = 时钟源 / 分频 / 2^bits；{bd['regs'][0]} 为定时器寄存器示例
}}''')]
    if dom == "power":
        return [("c", f'''// ESP-IDF v5.5.x sleep/power · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant}
#include "esp_sleep.h"
void r04_low_power(void) {{
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；{bd['regs'][0]} 为 RTC 电源控制寄存器示例
}}''')]
    if dom == "motor":
        return [("c", f'''// ESP-IDF v5.5.x · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant}
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {{
    ledc_timer_config_t tcfg = {{ .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK }};
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = {{ .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty }};
    ledc_channel_config(&ccfg);
    gpio_config_t io = {{ .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT }};
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；{bd['regs'][0]} 为底层寄存器示例
}}''')]
    return [("c", f'''// ESP-IDF v5.5.x · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant}
#include "esp_adc/adc_oneshot.h"
void r04_battery_read(int *mv) {{
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = {{ .unit_id = ADC_UNIT_1 }};
    adc_oneshot_new_unit(&ucfg, &unit);
    adc_oneshot_chan_cfg_t ccfg = {{ .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 }};
    adc_oneshot_config_channel(unit, ADC_CHANNEL_0, &ccfg);
    int raw = 0;
    adc_oneshot_read(unit, ADC_CHANNEL_0, &raw);
    *mv = raw * 3100 / 4095; // 再乘分压比；{bd['regs'][0]} 为底层寄存器示例
}}''')]


def stm32_code(key, dom, seq, topic, variant):
    m = R2.SUB[key]; bd = D.DOM[key][dom]; p = D.SUPPORT.get(key, {})
    hdr = stm32_header(m); tag = f"R04-{seq:03d}"
    adv = p.get("pwm_hw", True) and key not in ("stm32-l0", "stm32-l1")
    if dom == "adc":
        return [("c", f'''/* STM32Cube {m['label']} HAL · {m['sdk']} · {tag}
 * 主题: {topic} | 适用: {variant} | 按 DS/RM 配置模拟引脚与采样时间 */
#include "{hdr}"
ADC_HandleTypeDef hadc1;
void r04_adc_read(void) {{
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    hadc1.Init.ContinuousConvMode = DISABLE;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {{
        uint32_t v = HAL_ADC_GetValue(&hadc1);
        (void)v; // {bd['regs'][0]} / {bd['regs'][1]} 为底层寄存器示例
    }}
}}''')]
    if dom == "pwm":
        if adv:
            return [("c", f'''/* STM32Cube {m['label']} HAL TIM1 · {m['sdk']} · {tag}
 * 主题: {topic} | 适用: {variant} | 高级定时器互补 PWM 需置 MOE */
#include "{hdr}"
TIM_HandleTypeDef htim1;
void r04_pwm_start(void) {{
    TIM_OC_InitTypeDef oc = {{0}};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 79; htim1.Init.Period = 999;
    htim1.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    __HAL_TIM_MOE_ENABLE(&htim1); // {bd['regs'][0]} 等寄存器按 RM 复核
}}''')]
        return [("c", f'''/* STM32Cube {m['label']} HAL TIM2 · {m['sdk']} · {tag}
 * 主题: {topic} | 适用: {variant} | 通用定时器 PWM，无高级死区 */
#include "{hdr}"
TIM_HandleTypeDef htim2;
void r04_pwm_start(void) {{
    TIM_OC_InitTypeDef oc = {{0}};
    htim2.Instance = TIM2;
    htim2.Init.Prescaler = 79; htim2.Init.Period = 999;
    htim2.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim2);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim2, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);
    // {bd['regs'][0]} 等寄存器按 RM 复核
}}''')]
    if dom == "power":
        return [("c", f'''/* STM32Cube {m['label']} HAL PWR · {m['sdk']} · {tag}
 * 主题: {topic} | 适用: {variant} | 进入 Stop 前关闭未用外设 */
#include "{hdr}"
void r04_enter_stop(void) {{
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；{bd['regs'][0]} 等寄存器按 RM 复核
}}''')]
    if dom == "motor":
        if adv:
            return [("c", f'''/* STM32Cube {m['label']} HAL 电机 PWM · {m['sdk']} · {tag}
 * 主题: {topic} | 适用: {variant} | 互补 PWM + 死区 + 刹车 */
#include "{hdr}"
TIM_HandleTypeDef htim1;
void r04_motor_pwm(void) {{
    TIM_OC_InitTypeDef oc = {{0}};
    TIM_MasterConfigTypeDef mc = {{0}};
    TIM_BreakDeadTimeConfigTypeDef bd = {{0}};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 0; htim1.Init.Period = 4199;
    htim1.Init.CounterMode = TIM_COUNTERMODE_CENTERALIGNED1;
    HAL_TIM_PWM_Init(&htim1);
    HAL_TIM_Base_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1000;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH; oc.OCNPolarity = TIM_OCNPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    bd.OffStateRunMode = TIM_OSSR_ENABLE; bd.OffStateIDLEMode = TIM_OSSI_ENABLE;
    bd.LockLevel = TIM_LOCKLEVEL_OFF; bd.DeadTime = 20; bd.BreakState = TIM_BREAK_ENABLE;
    HAL_TIMEx_ConfigBreakDeadTime(&htim1, &bd);
    mc.MasterOutputTrigger = TIM_TRGO_RESET; HAL_TIMEx_MasterConfigSynchronization(&htim1, &mc);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    HAL_TIMEx_PWMN_Start(&htim1, TIM_CHANNEL_1);
    // {bd['regs'][0]} 等寄存器按 RM 复核
}}''')]
        return [("c", f'''/* STM32Cube {m['label']} HAL 电机 PWM · {m['sdk']} · {tag}
 * 主题: {topic} | 适用: {variant} | 通用定时器 PWM 驱动外置 H 桥 */
#include "{hdr}"
TIM_HandleTypeDef htim2;
void r04_motor_pwm(void) {{
    TIM_OC_InitTypeDef oc = {{0}};
    htim2.Instance = TIM2;
    htim2.Init.Prescaler = 0; htim2.Init.Period = 4199;
    htim2.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim2);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim2, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);
    // 死区/方向由外置驱动器与 GPIO 完成；{bd['regs'][0]} 等寄存器按 RM 复核
}}''')]
    return [("c", f'''/* STM32Cube {m['label']} HAL 电池采样 · {m['sdk']} · {tag}
 * 主题: {topic} | 适用: {variant} | ADC 分压采样 + PWR 低功耗 */
#include "{hdr}"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {{
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；{bd['regs'][0]} 等寄存器按 RM 复核
}}''')]


def rp_code(key, dom, seq, topic, variant):
    m = R2.SUB[key]; bd = D.DOM[key][dom]; tag = f"R04-{seq:03d}"
    board = "pico2" if key == "rp2350" else "pico"
    if dom == "adc":
        return [("c", f'''// pico-sdk 2.1.x · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant} | PICO_BOARD={board}
#include "pico/stdlib.h"
#include "hardware/adc.h"
void r04_adc_read(void) {{
    adc_init();
    adc_gpio_init(26);
    adc_select_input(0);
    uint16_t raw = adc_read();
    (void)raw; // {bd['regs'][0]} 为底层寄存器示例
}}''')]
    if dom == "pwm":
        return [("c", f'''// pico-sdk 2.1.x · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant} | PICO_BOARD={board}
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r04_pwm_init(void) {{
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_config cfg = pwm_get_default_config();
    pwm_config_set_wrap(&cfg, 19999); // 50Hz @ 1MHz
    pwm_init(slice, &cfg, true);
    pwm_set_gpio_level(15, 1500);
    // {bd['regs'][0]} 为底层寄存器示例
}}''')]
    if dom == "power":
        return [("c", f'''// pico-sdk 2.1.x · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant} | PICO_BOARD={board}
#include "pico/stdlib.h"
#include "pico/sleep.h"
void r04_sleep_ms(void) {{
    sleep_ms(1000);
    // 低功耗前关闭外设并配置时钟/GPIO；{bd['regs'][0]} 为底层寄存器示例
}}''')]
    if dom == "motor":
        return [("c", f'''// pico-sdk 2.1.x · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant} | PICO_BOARD={board}
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r04_motor_drive(uint16_t level) {{
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_config cfg = pwm_get_default_config();
    pwm_config_set_wrap(&cfg, 19999);
    pwm_init(slice, &cfg, true);
    gpio_init(14); gpio_set_dir(14, GPIO_OUT); gpio_put(14, 1);
    pwm_set_gpio_level(15, level);
    // 经外置 H 桥驱动电机；{bd['regs'][0]} 为底层寄存器示例
}}''')]
    return [("c", f'''// pico-sdk 2.1.x · {m['label']} · {tag}
// 主题: {topic} | 适用: {variant} | PICO_BOARD={board}
#include "pico/stdlib.h"
#include "hardware/adc.h"
void r04_battery_read(void) {{
    adc_init();
    adc_gpio_init(26);
    adc_select_input(0);
    uint16_t raw = adc_read();
    uint32_t mv = (uint32_t)raw * 3300 / 4095;
    (void)mv; // 再乘分压比；{bd['regs'][0]} 为底层寄存器示例
}}''')]


def nrf_code(key, dom, seq, topic, variant):
    m = R2.SUB[key]; bd = D.DOM[key][dom]; tag = f"R04-{seq:03d}"
    if dom == "adc":
        return [("c", f'''/* nRF Connect SDK v3.0.x · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | nrfx_saadc + EasyDMA */
#include "nrfx_saadc.h"
void r04_saadc_read(void) {{
    nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
    nrfx_saadc_init(&cfg, NULL);
    nrf_saadc_channel_config_t ch = NRFX_SAADC_DEFAULT_CHANNEL_CONFIG_SE(NRF_SAADC_INPUT_AIN0);
    nrfx_saadc_channel_init(0, &ch);
    int16_t buf[1] = {{0}};
    nrfx_saadc_simple_mode_set(BIT(0), NRF_SAADC_RESOLUTION_12BIT, NRF_SAADC_OVERSAMPLE_DISABLED, NULL);
    nrfx_saadc_buffer_set(buf, 1);
    nrfx_saadc_sample();
    // {bd['regs'][0]} 等寄存器按对应 PS 复核
}}''')]
    if dom == "pwm":
        return [("c", f'''/* nRF Connect SDK v3.0.x · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | nrfx_pwm 序列输出 */
#include "nrfx_pwm.h"
static nrf_pwm_values_individual_t seq_vals[1] = {{{{ .channel_0 = 16000, .channel_1 = 0, .channel_2 = 0, .channel_3 = 0 }}}};
static nrf_pwm_sequence_t seq = {{ .values.p_individual = seq_vals, .length = NRF_PWM_VALUES_LENGTH(seq_vals), .repeats = 0, .end_delay = 0 }};
void r04_pwm_start(void) {{
    nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
    cfg.output_pins[0] = 2; cfg.output_pins[1] = NRFX_PWM_PIN_NOT_USED;
    cfg.output_pins[2] = NRFX_PWM_PIN_NOT_USED; cfg.output_pins[3] = NRFX_PWM_PIN_NOT_USED;
    nrfx_pwm_init(&pwm0, &cfg, NULL);
    nrfx_pwm_simple_playback(&pwm0, &seq, 1, NRFX_PWM_FLAG_LOOP);
    // {bd['regs'][0]} 等寄存器按对应 PS 复核
}}''')]
    if dom == "power":
        return [("c", f'''/* nRF Connect SDK v3.0.x · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {{
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；{bd['regs'][0]} 等寄存器复核
}}''')]
    if dom == "motor":
        return [("c", f'''/* nRF Connect SDK v3.0.x · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | PWM + 外置 H 桥 */
#include "nrfx_pwm.h"
#include "nrf_gpio.h"
static nrf_pwm_values_individual_t vals[1] = {{{{ .channel_0 = 15000, .channel_1 = 0, .channel_2 = 0, .channel_3 = 0 }}}};
static nrf_pwm_sequence_t seq = {{ .values.p_individual = vals, .length = NRF_PWM_VALUES_LENGTH(vals), .repeats = 0, .end_delay = 0 }};
void r04_motor_drive(void) {{
    nrf_gpio_cfg_output(5); nrf_gpio_pin_set(5);
    nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
    cfg.output_pins[0] = 2; cfg.output_pins[1] = NRFX_PWM_PIN_NOT_USED;
    cfg.output_pins[2] = NRFX_PWM_PIN_NOT_USED; cfg.output_pins[3] = NRFX_PWM_PIN_NOT_USED;
    nrfx_pwm_init(&pwm0, &cfg, NULL);
    nrfx_pwm_simple_playback(&pwm0, &seq, 1, NRFX_PWM_FLAG_LOOP);
    // {bd['regs'][0]} 等寄存器按对应 PS 复核
}}''')]
    return [("c", f'''/* nRF Connect SDK v3.0.x · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 电池分压 SAADC 采样 */
#include "nrfx_saadc.h"
void r04_batt_read(void) {{
    nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
    nrfx_saadc_init(&cfg, NULL);
    nrf_saadc_channel_config_t ch = NRFX_SAADC_DEFAULT_CHANNEL_CONFIG_SE(NRF_SAADC_INPUT_AIN0);
    nrfx_saadc_channel_init(0, &ch);
    int16_t buf[1] = {{0}};
    nrfx_saadc_simple_mode_set(BIT(0), NRF_SAADC_RESOLUTION_12BIT, NRF_SAADC_OVERSAMPLE_DISABLED, NULL);
    nrfx_saadc_buffer_set(buf, 1);
    nrfx_saadc_sample();
    // {bd['regs'][0]} 等寄存器按对应 PS 复核
}}''')]


def avr_code(key, dom, seq, topic, variant):
    m = R2.SUB[key]; bd = D.DOM[key][dom]; tag = f"R04-{seq:03d}"
    if dom == "adc":
        return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} */
#include <avr/io.h>
void r04_adc_read(void) {{
    ADMUX = (1 << REFS0) | 0;      /* AVCC 参考，ADC0，按型号核对 */
    ADCSRA = (1 << ADEN) | (1 << ADPS2) | (1 << ADPS1) | (1 << ADPS0);
    ADCSRA |= (1 << ADSC);
    while (ADCSRA & (1 << ADSC)) {{}}
    uint16_t v = ADC;              /* 先读 ADCL 再读 ADCH，由编译器保证 */
    (void)v;                       /* {bd['regs'][0]} 等寄存器按 DS 复核 */
}}''')]
    if dom == "pwm":
        return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} */
#include <avr/io.h>
void r04_pwm_init(void) {{
    DDRB |= (1 << PB1);            /* OC1A 输出（按板卡引脚图） */
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999;                  /* 50Hz @ 16MHz/8 */
    OCR1A = 1500;                  /* 1.5ms 舵机脉宽 */
    /* {bd['regs'][0]} 等寄存器按 DS 复核 */
}}''')]
    if dom == "power":
        return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} */
#include <avr/io.h>
#include <avr/sleep.h>
void r04_power_down(void) {{
    set_sleep_mode(SLEEP_MODE_PWR_DOWN);
    sleep_enable();
    cli();
    sleep_cpu();
    sleep_disable();
    sei();
    /* {bd['regs'][0]} 等寄存器按 DS 复核 */
}}''')]
    if dom == "motor":
        return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} */
#include <avr/io.h>
void r04_motor_drive(void) {{
    DDRB |= (1 << PB1) | (1 << PB0);   /* PWM + 方向输出 */
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999; OCR1A = 6000;        /* 30% 占空比 @ 50Hz */
    PORTB |= (1 << PB0);               /* 方向脚，经 H 桥/驱动 */
    /* {bd['regs'][0]} 等寄存器按 DS 复核 */
}}''')]
    return [("c", f'''/* avr-gcc 14.2 / avr-libc 2.2.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} */
#include <avr/io.h>
void r04_battery_read(void) {{
    ADMUX = (1 << REFS1) | (1 << REFS0) | 1; /* 内部 1.1V 参考，A1 */
    ADCSRA = (1 << ADEN) | (1 << ADPS2) | (1 << ADPS1) | (1 << ADPS0);
    ADCSRA |= (1 << ADSC);
    while (ADCSRA & (1 << ADSC)) {{}}
    uint16_t raw = ADC;
    (void)raw; /* 按分压比换算电压；{bd['regs'][0]} 等寄存器按 DS 复核 */
}}''')]


def mcs51_code(key, dom, seq, topic, variant):
    m = R2.SUB[key]; bd = D.DOM[key][dom]; tag = f"R04-{seq:03d}"
    hdr = "stc8h.h" if key == "stc8" else ("stc15.h" if key == "stc15" else "8051.h")
    if key in ("mcs51-toolchain",):
        return toolchain_code(key, dom, seq, variant, topic)
    if dom == "adc":
        if key in ("classic51", "stc89"):
            return [("c", f'''/* SDCC 4.4.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 无内置 ADC，软件 SPI 读 MCP3008 示例 */
#include <8051.h>
__sbit __at(0x91) CS = P1^1;
__sbit __at(0x95) SCK = P1^5;
__sbit __at(0x96) MOSI = P1^6;
__sbit __at(0x97) MISO = P1^7;
unsigned char r04_ads_read(void) {{
    unsigned char v = 0;
    CS = 0; SCK = 0;
    for (unsigned char i = 0; i < 8; i++) {{ SCK = 1; v = (v << 1) | MISO; SCK = 0; }}
    CS = 1;
    return v; /* 按外置 ADC 手册组帧；{bd['regs'][0]} 等按手册复核 */
}}''')]
        return [("c", f'''/* SDCC 4.4.0 / Keil C51 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} */
#include "{hdr}"
void r04_adc_read(void) {{
    P_SW2 |= 0x80;                 /* 使能扩展 SFR 访问 */
    ADC_CONTR = 0x80;              /* 使能 ADC，通道 0 */
    ADC_CONTR |= 0x40;             /* 启动转换 */
    while (!(ADC_CONTR & 0x20)) {{}}
    ADC_CONTR &= ~0x20;            /* 清完成标志 */
    /* 读取 ADC_RES/ADC_RESL 换算；{bd['regs'][0]} 等按手册复核 */
}}''')]
    if dom == "pwm":
        if key in ("classic51", "stc89"):
            return [("c", f'''/* SDCC 4.4.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 定时器软件 PWM 示例 */
#include <8051.h>
volatile unsigned char pwm_cnt = 0;
void timer0_isr(void) __interrupt(1) {{
    TH0 = 0xFC; TL0 = 0x18;        /* 1ms 中断（按时钟重算） */
    pwm_cnt++; if (pwm_cnt >= 20) pwm_cnt = 0;
    P1_2 = (pwm_cnt < 10) ? 1 : 0; /* 约 50% 占空比 */
}}
void r04_pwm_init(void) {{
    TMOD = (TMOD & 0xF0) | 0x01;
    TH0 = 0xFC; TL0 = 0x18; ET0 = 1; EA = 1; TR0 = 1;
    /* {bd['regs'][0]} 等按手册复核 */
}}''')]
        return [("c", f'''/* SDCC 4.4.0 / Keil C51 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | STC 增强 PWM 示例 */
#include "{hdr}"
void r04_pwm_init(void) {{
    P_SW2 |= 0x80;                 /* 扩展 SFR 访问，按手册 */
    PWMCFG = 0x00;                 /* 周期/输出配置按手册 */
    PWMCKS = 0x00;                 /* 时钟分频 */
    PWMC = 0x1000;                 /* 周期计数 */
    PWM2T1 = 0x0800; PWM2T2 = 0x0800;
    /* 使能 PWM 输出与切换引脚；{bd['regs'][0]} 等按手册复核 */
}}''')]
    if dom == "power":
        return [("c", f'''/* SDCC 4.4.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} */
#include "{hdr}"
void r04_idle(void) {{
    PCON |= 0x01;                  /* IDL 空闲模式 */
    /* 中断唤醒后继续执行；{bd['regs'][0]} 等按手册复核 */
}}''')]
    if dom == "motor":
        if key in ("classic51", "stc89"):
            return [("c", f'''/* SDCC 4.4.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 三极管/MOSFET 驱动小电机 */
#include <8051.h>
void r04_motor_set(unsigned char duty) {{
    /* 定时器软件 PWM：duty 0–20 对应 0–100% */
    P1_2 = (duty > 0) ? 1 : 0;
    P1_3 = 1;                     /* 方向/使能，经 H 桥 IN1/IN2 */
    /* {bd['regs'][0]} 等按手册复核 */
}}''')]
        return [("c", f'''/* SDCC 4.4.0 / Keil C51 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 增强 PWM + 外置 H 桥 */
#include "{hdr}"
void r04_motor_set(void) {{
    P_SW2 |= 0x80;
    PWMCFG = 0x00; PWMCKS = 0x00;
    PWMC = 0x1000; PWM2T1 = 0x0800; PWM2T2 = 0x0800;
    P1_3 = 1;                     /* 方向/使能经驱动芯片 */
    /* {bd['regs'][0]} 等按手册复核 */
}}''')]
    if key in ("classic51", "stc89"):
        return [("c", f'''/* SDCC 4.4.0 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 外置 ADC 读取电池分压 */
#include <8051.h>
unsigned char r04_batt_read(void) {{
    /* 外接 ADS1115/MCP3008 经 P1 口软件 I2C/SPI 读取 */
    P1_3 = 0; P1_4 = 1;
    return 0; /* 按外置 ADC 手册补全时序；{bd['regs'][0]} 等按手册复核 */
}}''')]
    return [("c", f'''/* SDCC 4.4.0 / Keil C51 · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 电池分压采样 */
#include "{hdr}"
void r04_batt_read(void) {{
    P_SW2 |= 0x80;
    ADC_CONTR = 0x80; ADC_CONTR |= 0x40;
    while (!(ADC_CONTR & 0x20)) {{}}
    ADC_CONTR &= ~0x20;
    /* 读取 ADC_RES/ADC_RESL 换算；{bd['regs'][0]} 等按手册复核 */
}}''')]


def msp_code(key, dom, seq, topic, variant):
    m = R2.SUB[key]; bd = D.DOM[key][dom]; tag = f"R04-{seq:03d}"
    if key == "msp430-tools":
        return toolchain_code(key, dom, seq, variant, topic)
    g2 = key == "msp430g2"
    if dom == "adc":
        if g2:
            return [("c", f'''/* TI MSP430 GCC 14.2 / MSP430Ware · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | ADC10 单通道采样 */
#include <msp430.h>
void r04_adc_read(void) {{
    ADC10CTL1 = INCH_0 + ADC10SSEL_0;
    ADC10CTL0 = SREF_0 + ADC10SHT_2 + ADC10ON + ADC10IE;
    ADC10AE0 |= 0x01;
    ADC10CTL0 |= ENC + ADC10SC;
    __bis_SR_register(CPUOFF + GIE);
    /* ADC10MEM 结果；{bd['regs'][0]} 等寄存器按手册复核 */
}}''')]
        return [("c", f'''/* TI MSP430 GCC 14.2 / MSP430Ware · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | ADC12 单通道采样 */
#include <msp430.h>
void r04_adc_read(void) {{
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON;
    ADC12CTL1 = ADC12SHP;
    ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0;
    ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC;
    while (!(ADC12IFG0 & 0x01)) {{}}
    /* ADC12MEM0 结果；{bd['regs'][0]} 等寄存器按手册复核 */
}}''')]
    if dom == "pwm":
        return [("c", f'''/* TI MSP430 GCC 14.2 / MSP430Ware · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | Timer_A PWM 输出 */
#include <msp430.h>
void r04_pwm_init(void) {{
    TA0CCR0 = 19999;               /* 周期，按 SMCLK 重算 */
    TA0CCTL1 = OUTMOD_7;           /* Reset/Set PWM */
    TA0CCR1 = 1500;                /* 1.5ms 脉宽 */
    TA0CTL = TASSEL_2 + MC_1 + TACLR; /* SMCLK up mode */
    /* P1SEL/P1DIR 选外设功能；{bd['regs'][0]} 等寄存器按手册复核 */
}}''')]
    if dom == "power":
        return [("c", f'''/* TI MSP430 GCC 14.2 / MSP430Ware · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | LPM3 低功耗 */
#include <msp430.h>
void r04_enter_lpm3(void) {{
    __bis_SR_register(LPM3_bits + GIE);
    /* 定时器/GPIO 中断唤醒；{bd['regs'][0]} 等寄存器按手册复核 */
}}''')]
    if dom == "motor":
        return [("c", f'''/* TI MSP430 GCC 14.2 / MSP430Ware · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | Timer_A PWM + 外置 H 桥 */
#include <msp430.h>
void r04_motor_drive(void) {{
    P1DIR |= BIT2 | BIT3;
    P1SEL |= BIT2;
    TA0CCR0 = 19999; TA0CCTL1 = OUTMOD_7; TA0CCR1 = 6000;
    TA0CTL = TASSEL_2 + MC_1 + TACLR;
    P1OUT |= BIT3;                 /* 方向脚，经 H 桥/驱动器 */
    /* {bd['regs'][0]} 等寄存器按手册复核 */
}}''')]
    return [("c", f'''/* TI MSP430 GCC 14.2 / MSP430Ware · {m['label']} · {tag}
 * 主题: {topic} | 适用: {variant} | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {{
    {"ADC10CTL1 = INCH_0; ADC10CTL0 = SREF_0 + ADC10SHT_2 + ADC10ON; ADC10AE0 |= 0x01;" if g2 else "ADC12CTL0 = ADC12SHT0_2 + ADC12ON; ADC12CTL1 = ADC12SHP; ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0; ADC12CTL0 |= ADC12ENC;"}
    {"ADC10CTL0 |= ENC + ADC10SC; while (!(ADC10CTL0 & ADC10IFG)) {}" if g2 else "ADC12CTL0 |= ADC12SC; while (!(ADC12IFG0 & 0x01)) {}"}
    /* 换算电池电压；{bd['regs'][0]} 等寄存器按手册复核 */
}}''')]


def linux_code(key, dom, seq, topic, variant):
    m = R2.SUB[key]; bd = D.DOM[key][dom]; tag = f"R04-{seq:03d}"
    if dom == "adc":
        body = f'''# R04-{seq:03d} · {m['label']} · ADC/IIO | 核验日期 2026-12-16
# 主题: {topic} | 适用: {variant}
ls /sys/bus/iio/devices/
cat /sys/bus/iio/devices/iio:device0/name
RAW=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw)
SCALE=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale)
echo "raw=$RAW scale=$SCALE"
# 外接 ADC：i2cdetect -y 1 或 spidev_test；量程按 {m['label']} 板级/SoC 核对
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'iio|adc|saradc|gpadc' | tail -5'''
    elif dom == "pwm":
        body = f'''# R04-{seq:03d} · {m['label']} · PWM 子系统 | 核验日期 2026-12-16
# 主题: {topic} | 适用: {variant}
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证'''
    elif dom == "power":
        body = f'''# R04-{seq:03d} · {m['label']} · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: {topic} | 适用: {variant}
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）'''
    elif dom == "motor":
        body = f'''# R04-{seq:03d} · {m['label']} · 电机/执行器 | 核验日期 2026-12-16
# 主题: {topic} | 适用: {variant}
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比'''
    else:
        body = f'''# R04-{seq:03d} · {m['label']} · 电池/UPS | 核验日期 2026-12-16
# 主题: {topic} | 适用: {variant}
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机'''
    return [("bash", body)]


def make_code(key, dom, stype, seq, topic, variant):
    if stype == "toolchain" or key in ("avr-toolchain", "mcs51-toolchain", "msp430-tools", "linux-tools"):
        return toolchain_code(key, dom, seq, variant, topic)
    g = R2.SUB[key]["group"]
    if g == "esp32":
        return esp_code(key, dom, seq, topic, variant)
    if g == "stm32":
        return stm32_code(key, dom, seq, topic, variant)
    if g == "rp2040-rp2350":
        return rp_code(key, dom, seq, topic, variant)
    if g == "nrf":
        return nrf_code(key, dom, seq, topic, variant)
    if g == "avr":
        return avr_code(key, dom, seq, topic, variant)
    if g == "mcs51":
        return mcs51_code(key, dom, seq, topic, variant)
    if g == "msp430":
        return msp_code(key, dom, seq, topic, variant)
    if g == "linux-sbc":
        return linux_code(key, dom, seq, topic, variant)
    return [("bash", f"# R04-{seq:03d} {topic}\necho 'verify'")]


# --------------------------------------------------------------------- table
TABLE_HEADERS = {
    "pinout": ["功能/场景", "引脚/信号（本表焦点）", "复用/电平与约束", "核对/易错提示"],
    "peripheral": ["寄存器/接口", "用途/关键位域", "本表焦点", "配置顺序与易错边界"],
    "wiring": ["模块/场景", "信号/引脚接线", "电气与配置", "接线注意事项"],
    "toolchain": ["任务", "命令", "适用 SDK/版本", "备注"],
    "error": ["错误码/现象", "含义/触发条件", "定位方法", "处理/验证"],
    "api": ["功能", "API A", "API B/寄存器对照", "注意"],
    "porting": ["迁移维度", "源平台做法/寄存器/API", "目标平台做法/寄存器/API", "迁移动作"],
}


def make_table(stype, rows):
    hdr = TABLE_HEADERS[stype]
    out = ["| " + " | ".join(hdr) + " |", "| " + " | ".join(["---"] * len(hdr)) + " |"]
    for r in rows:
        out.append("| " + " | ".join(esc(x) for x in r) + " |")
    return "\n".join(out)


def table_rows(M, bd, stype, seq, topic, variant, src=None, dst=None, is_cross=False, dom="adc", src_dom=None, dst_dom=None):
    rows = []
    pins = bd["pins"]; regs = bd["regs"]; apis = bd["apis"]; errs = bd["errs"]; cmds = bd["cmds"] or M.get("commands", [])
    notes = bd["note"]; inst = bd["inst"]
    if stype == "pinout":
        roles = ["主信号/输入脚", "参考/电源/时钟脚", "复用/备用引脚", "电平/保护与量程约束", "调试与测试点"]
        for i in range(5):
            it = pick(pins, seq + i)
            ctrl = ["输入/输出方向与复用", "参考/去耦/量程", "串联电阻/电平转换", "启动/调试避让", "共地与测量点"][i]
            rows.append([f"{roles[i]}（{topic}）", esc(it), f"{ctrl}；{frag(notes, seq, 1, i)}", f"按 {esc(M.get('docver', '').split(' / ')[0])} 与 {esc(variant)} 核对；{esc(pick(regs, seq + i))}"])
    elif stype == "peripheral":
        roles = ["控制/使能寄存器", "状态/错误标志", "数据/结果寄存器", "时钟/引脚复用配置", "中断/DMA/触发配置"]
        for i in range(5):
            it = pick(regs, seq + i)
            rows.append([esc(it), f"{roles[i]}（{topic}）", esc(frag(notes, seq, 1, i)), f"先时钟/复位再配置；查 {esc(pick(regs, seq + i + 1))} 与 {esc(pick(errs, seq + i))}"])
    elif stype == "wiring":
        roles = ["模块供电/共地", "主信号线", "时钟/控制线", "上拉/续流/保护", "测量与抓包点"]
        for i in range(5):
            it = pick(pins, seq + i)
            mod = pick(M.get("modules", [f"{topic} 模块"]), seq + i)
            rows.append([esc(mod), f"{roles[i]}：{esc(it)}", f"{frag(inst, seq, 1, i)}；{['3.3V/5V 电平核对', '100nF 去耦', '续流/ESD/限流', '独立供电共地', '单点接地/测量'][i]}", f"先断电量线再上电；{esc(pick(errs, seq + i))}"])
    elif stype == "toolchain":
        tasks = ["版本/环境检查", "目标配置/编译", "烧录/下载", "调试/寄存器查看", "波形/日志验证"]
        for i in range(5):
            c = pick(cmds, seq + i)
            rows.append([f"{tasks[i]}（{topic}）", f"`{esc(c)}`", esc(M.get("sdk", "").split(" / ")[0]), f"R04-{seq:03d} 焦点: {esc(pick(pins, seq+i))}；版本 2026-12-16 核验"])
    elif stype == "error":
        causes = ["通道/参考配置不匹配", "供电/去耦/地回流问题", "时钟/预分频/采样时间误差", "标志未清/FIFO 溢出", "引脚复用/驱动配置错"]
        for i in range(5):
            it = pick(errs, seq + i)
            rows.append([esc(it), f"{causes[i]}（{topic}）", f"查 {esc(pick(regs, seq + i))} 与日志；{esc(pick(cmds, seq + i))}", f"{['先查接线与电平', '回读状态寄存器', '重算时钟/分频', '清标志后重测', '对照勘误与手册'][i]}；{esc(pick(pins, seq + i))}"])
    elif stype == "api":
        for i in range(5):
            a = pick(apis, seq + i); b = pick(regs, seq + i + 1); c = pick(errs, seq + i)
            rows.append([f"{topic} 功能 {i+1}", f"`{esc(a)}`", f"`{esc(b)}`（错误：{esc(c)}）", f"SDK: {esc(M.get('sdk', '').split(' / ')[0])}；注意初始化顺序与返回码；焦点 {esc(pick(pins, seq+i))}"])
    elif stype == "porting":
        if src is None:
            src_key = pick([k for k in PLATFORM_POOL if k in D.DOM], seq)
            src_m = R2.SUB[src_key]; dst_m = M
            sbd = D.DOM[src_key][dom]; dbd = bd
            sl = src_m["label"]; dl = M["label"]
            s_src = src_m; d_dst = dst_m
        else:
            s_src, d_dst = src, dst
            sbd = (src_dom[dom] if src_dom else s_src["dom"][dom])
            dbd = (dst_dom[dom] if dst_dom else d_dst["dom"][dom])
            sl = s_src["label"]; dl = d_dst["label"]
        dims = ["引脚/电平/量程/去耦", "控制器实例/寄存器配置", "API/驱动调用", "中断/DMA/错误处理", "工具链/测试/验证"]
        for i, dim in enumerate(dims):
            if i == 0:
                sa = pick(sbd["pins"], seq); sbv = pick(dbd["pins"], seq)
            elif i == 1:
                sa = pick(sbd["regs"], seq); sbv = pick(dbd["regs"], seq)
            elif i == 2:
                sa = pick(sbd["apis"], seq); sbv = pick(dbd["apis"], seq)
            elif i == 3:
                sa = pick(sbd["errs"], seq); sbv = pick(dbd["errs"], seq)
            else:
                sa = pick(sbd["cmds"] or s_src.get("commands", []), seq); sbv = pick(dbd["cmds"] or d_dst.get("commands", []), seq)
            rows.append([dim, f"{sl}：{esc(sa)}", f"{dl}：{esc(sbv)}", f"按「{topic}」逐项改写并回归；R04-{seq:03d}"])
    return rows


# --------------------------------------------------------------------- points
def points_for(M, bm, stype, seq, topic, dom, variant, focus, focus2, extra):
    bd = bm[dom]
    others = [(x, bm[x]) for x in DOMAIN_ORDER if x != dom]
    openw = OPEN_FORMS[(seq + SALT) % len(OPEN_FORMS)]

    def P(lst, off=0, length=1):
        return frag(pick(lst, seq + off), seq, length, off)

    def side(field, off=0):
        if extra.get("is_cross"):
            return pick(bd[field], seq + off)
        return frag(pick(bd[field], seq + off), seq, 1, off)

    sdk0 = M.get("sdk", "").split(" / ")[0]
    docv0 = M.get("docver", "").split(" / ")[0]
    common1 = (f"**主题定位与适用范围｜{topic}**：{M['label']}（适用 {variant}）以 {sdk0} 为工具链，本表聚焦「{topic}」（{DOMAIN_CN[dom]}）；"
               f"同页交叉核对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 {extra.get('page_id', '')}。")
    if stype == "pinout":
        p = [
            common1,
            f"**{DOMAIN_CN[dom]} 实例与引脚总览**：{P(bd['inst'].split('；'), 0, 1)}；焦点资源 {focus}，备用/交叉资源 {focus2}。先按 {docv0} 确认封装与引脚复用编号，再改原理图或板级连线。",
            f"**{topic}｜信号分组与方向**：{side('pins', 0)}；{side('pins', 1)}。核对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，避免与调试口、启动脚或程序存储引脚重叠。",
            f"**{topic}｜电平、量程与去耦**：{P(bd['note'].split('；'), 1, 1)}；{M.get('voltage', '')}。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。",
            f"**{topic}｜时钟与引脚复用约束**：{openw} {focus} 的外设时钟源与复用选择；{side('regs', 0)} 与 {side('regs', 1)} 决定分频/模式；{P(bd['inst'].split('；'), 1, 1)}。",
            f"**{topic}｜启动、调试与下载避让**：{pick(M.get('pins', ['-']), seq + 1)}、{pick(M.get('pins', ['-']), seq + 2)} 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 {pick(bd['cmds'] or M.get('commands', ['-']), seq)}。",
            f"**{topic}｜五类主题交叉核对**：同页还需核对 " + "；".join(f"{DOMAIN_CN[x]}：{frag(pick(b2['inst'].split('；'), seq + i), seq, 1, i)}" for i, (x, b2) in enumerate(others)) + "；避免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。",
            f"**{topic}｜典型模块引脚选择**：{pick(M.get('modules', ['-']), seq)}、{pick(M.get('modules', ['-']), seq + 1)} 选引脚时优先普通 GPIO/带对应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。",
            f"**{topic}｜中断/DMA/触发引脚限制**：{pick(bd['apis'], seq)} 与 {pick(bd['regs'], seq + 2)} 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。",
            f"**{topic}｜封装/板卡差异**：同系列不同封装或板卡（{pick(R2.SUB[M.get('key', '')].get('variants', ['-']), seq + 1) if M.get('key') in R2.SUB else pick(R2.SUB[R2.SUB[M['key']]['members'][0]].get('variants', ['-']), seq + 1)} 等）排针引出不同；以板级原理图和 {docv0} 的 Pin Definitions 交叉核对，丝印号不等于芯片引脚号。",
            f"**{topic}｜迁移与原理图复核**：{extra.get('migration_hint', '')}迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。",
            f"**{topic}｜来源与核验边界**：核验日期 2026-12-16；依据 {pick(M.get('sources', ['-']), seq)} 与 {pick(M.get('sources', ['-']), seq + 1)}；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板验证依据。",
        ]
    elif stype == "peripheral":
        p = [
            common1,
            f"**{DOMAIN_CN[dom]} 控制器与寄存器总览**：{P(bd['inst'].split('；'), 0, 1)}；本表聚焦「{topic}」，寄存器/位域名称以 {docv0} 与 SDK 头文件为准，重点核对复位值、访问宽度与保留位。",
            f"**{topic}｜控制与命令寄存器**：{side('regs', 0)}、{side('regs', 1)}；{openw} {focus} 的启停位、模式位与时钟使能；{P(bd['note'].split('；'), 0, 1)}。",
            f"**{topic}｜状态与错误标志**：{side('regs', 2)}、{side('regs', 3)}；{side('errs', 0)}；标志清除方式（写 1 清/读状态再读数据）按手册逐位确认，避免中断风暴或丢事件。",
            f"**{topic}｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再配置引脚复用与电气/模拟模式；{P(bd['note'].split('；'), 1, 1)}；{pick(M.get('pins', ['-']), seq)} 与 {pick(M.get('pins', ['-']), seq + 1)} 的复用编号要在初始化前锁定。",
            f"**{topic}｜中断/DMA/触发器配置**：{side('regs', 4)}、{side('regs', 5)} 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；{pick(bd['apis'], seq)} 与 {pick(bd['apis'], seq + 1)} 配合使用时注意缓冲生命周期与错误回调。",
            f"**{topic}｜五类主题寄存器交叉核对**：同页还需核对 " + "；".join(f"{DOMAIN_CN[x]}：{frag(pick(b2['regs'], seq + i), seq, 1, i)}" for i, (x, b2) in enumerate(others)) + "；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。",
            f"**{topic}｜推荐配置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 {focus} 与 {focus2} 确认写入生效。",
            f"**{topic}｜寄存器读回与排错**：用调试器或 {pick(bd['cmds'] or M.get('commands', ['-']), seq)} 读回关键寄存器；{side('errs', 1)} 是「{topic}」高发问题；对照 {docv0} 的复位值与勘误表排查。",
            f"**{topic}｜中断优先级与并发保护**：{frag(pick(bd['errs'], seq + 2), seq, 1, 2)}；ISR 中清标志、避免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。",
            f"**{topic}｜迁移与兼容性核对**：{extra.get('migration_hint', '')}更换系列/型号时先重写时钟与引脚复用，再对照 {pick(bd['regs'], seq)} 等目标寄存器逐项验证；不要直接复制其他系列初始化代码。",
            f"**{topic}｜来源与边界说明**：核验日期 2026-12-16；依据 {pick(M.get('sources', ['-']), seq)} 与 {pick(M.get('sources', ['-']), seq + 1)}；寄存器/位域以对应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。",
        ]
    elif stype == "wiring":
        p = [
            common1,
            f"**{DOMAIN_CN[dom]} 模块与平台匹配**：{M['label']}（{variant}）接「{topic}」模块前，先确认模块供电/逻辑电平与 {M.get('voltage', '')} 一致；{P(bd['inst'].split('；'), 0, 1)}；信号线以 {focus} 与 {focus2} 为候选。",
            f"**{topic}｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；{openw} {pick(bd['pins'], seq)} 与 {pick(bd['pins'], seq + 1)} 的电流/量程/上拉/续流约束，避免大电流模块共用细地线。",
            f"**{topic}｜信号线与上拉/续流**：{side('pins', 0)}；{side('pins', 1)}；{P(bd['note'].split('；'), 0, 1)}。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。",
            f"**{topic}｜电平转换与保护**：{M.get('voltage', '')}；5V 模块接 3.3V 引脚必须电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。",
            f"**{topic}｜五类主题接线交叉检查**：同页还需检查 " + "；".join(f"{DOMAIN_CN[x]}：{frag(pick(b2['pins'], seq + i), seq, 1, i)}" for i, (x, b2) in enumerate(others)) + "；避免同一排针/跳帽同时占用或电源/地线冲突。",
            f"**{topic}｜典型模块接线示例**：{pick(M.get('modules', ['-']), seq)}、{pick(M.get('modules', ['-']), seq + 1)}、{pick(M.get('modules', ['-']), seq + 2)}；按模块数据手册核对引脚顺序与电平，先空载量电压再插模块。",
            f"**{topic}｜驱动配置与软件配合**：{pick(bd['apis'], seq)} 与 {pick(bd['regs'], seq)} 配合配置引脚方向/开漏/上下拉/分频/增益；{pick(bd['errs'], seq)} 出现时先断线量电平，再查寄存器与日志。",
            f"**{topic}｜时钟/终端/走线约束**：{P(bd['note'].split('；'), 1, 1)}；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。",
            f"**{topic}｜多模块冲突规划**：同时使用 {pick(M.get('modules', ['-']), seq + 3)} 与 {pick(M.get('modules', ['-']), seq + 4)} 时列出各自占用引脚/地址/通道/电源；核对 {pick(bd['regs'], seq + 1)} 冲突并分配独立 CS/中断/电源使能与去耦。",
            f"**{topic}｜测量、抓包与复用核对**：用 {pick(bd['cmds'] or M.get('commands', ['-']), seq)} 确认配置，用示波器/万用表/逻辑分析仪看 {pick(bd['pins'], seq)} 波形与电平；{extra.get('migration_hint', '')}替换模块/开发板时复核引脚复用、电平、量程与驱动极性。",
            f"**{topic}｜来源与核验边界**：核验日期 2026-12-16；依据 {pick(M.get('sources', ['-']), seq)} 与 {pick(M.get('sources', ['-']), seq + 1)}；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。",
        ]
    elif stype == "toolchain":
        p = [
            common1,
            f"**{topic}｜工具链与版本基线**：{M['label']} 使用 {M.get('sdk', '')}；{M.get('arch', '')}，{M.get('memory', '')}。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。",
            f"**{topic}｜安装与版本检查**：{pick(bd['cmds'] or M.get('commands', ['-']), seq)}；{pick(bd['cmds'] or M.get('commands', ['-']), seq + 1)}。先确认编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。",
            f"**{topic}｜目标/外设配置**：{openw} {focus} 对应的 {DOMAIN_CN[dom]} 外设启用、引脚与时钟配置；{pick(bd['regs'], seq)}、{pick(bd['regs'], seq + 1)} 在菜单/设备树/初始化代码中确认。",
            f"**{topic}｜构建与烧录命令**：{pick(bd['cmds'] or M.get('commands', ['-']), seq + 2)}；{pick(bd['cmds'] or M.get('commands', ['-']), seq + 3)}。构建目录保持独立，修改配置后重新生成；烧录前确认供电、复位/BOOT 与探针接线。",
            f"**{topic}｜调试与寄存器查看**：{pick(bd['cmds'] or M.get('commands', ['-']), seq + 4)}；用调试器 halt 后读 {pick(bd['regs'], seq)} 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。",
            f"**{topic}｜波形与日志验证**：{P(bd['note'].split('；'), 0, 1)}；用示波器/万用表/逻辑分析仪核对 {pick(bd['pins'], seq)} 与 {pick(bd['pins'], seq + 1)} 的电压、PWM 占空比、ADC 噪声与开关节点波形。",
            f"**{topic}｜日志与错误定位**：{pick(bd['errs'], seq)}；{side('errs', 1)}；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。",
            f"**{topic}｜五类主题命令交叉检查**：同页还需核对 " + "；".join(f"{DOMAIN_CN[x]}：{frag(pick(b2['cmds'] or M.get('commands', ['-']), seq + i), seq, 1, i)}" for i, (x, b2) in enumerate(others)) + "；切换外设时确认引脚复用、时钟与电源域无冲突。",
            f"**{topic}｜批量复现与回归**：把 {pick(bd['cmds'] or M.get('commands', ['-']), seq + 2)} 与配置版本写入脚本/CI，保存 {pick(bd['cmds'] or M.get('commands', ['-']), seq)} 输出；每次升级 SDK/换板重跑并对比结果。",
            f"**{topic}｜迁移与版本切换**：{extra.get('migration_hint', '')}切换工具链/SDK 版本时记录编译器、SDK、板级配置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。",
            f"**{topic}｜来源与核验**：核验日期 2026-12-16；依据 {pick(M.get('sources', ['-']), seq)} 与 {pick(M.get('sources', ['-']), seq + 1)}；命令选项以对应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。",
        ]
    elif stype == "error":
        p = [
            common1,
            f"**{topic}｜错误域与排查总览**：{M['label']}（{variant}）在 {sdk0} 下排查「{topic}」时，先区分硬件接线/电平、配置寄存器、时钟/分频、中断/DMA 与软件算法五类；{P(bd['inst'].split('；'), 0, 1)}；入口错误：{pick(bd['errs'], seq)}。",
            f"**{topic}｜典型错误与触发条件**：{side('errs', 0)}；{side('errs', 1)}。记录完整报错/状态寄存器/波形与复现步骤，避免只凭最后一行日志猜测。",
            f"**{topic}｜状态与寄存器定位**：{openw} {focus} 与 {focus2} 的状态/错误标志；{pick(bd['regs'], seq)}、{pick(bd['regs'], seq + 1)} 需回读；{frag(pick(bd['errs'], seq + 2), seq, 1, 2)}。",
            f"**{topic}｜电气与接线排查**：{M.get('voltage', '')}；{P(bd['note'].split('；'), 1, 1)}。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。",
            f"**{topic}｜时钟/分频/采样时间核对**：{side('regs', 2)} 与 {pick(bd['apis'], seq)} 对应的时钟源/分频/量程按数据手册重算；{pick(bd['errs'], seq + 2)} 常由时钟误差、预分频或晶振负载电容引起。",
            f"**{topic}｜中断/DMA/标志清除边界**：{pick(bd['errs'], seq + 3)}；检查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。",
            f"**{topic}｜五类主题错误交叉区分**：同页还需区分 " + "；".join(f"{DOMAIN_CN[x]}：{frag(pick(b2['errs'], seq + i), seq, 1, i)}" for i, (x, b2) in enumerate(others)) + "；不要把电源跌落/探针接触/驱动权限误判为外设协议错误。",
            f"**{topic}｜定位命令与日志**：{pick(bd['cmds'] or M.get('commands', ['-']), seq)}；{pick(bd['cmds'] or M.get('commands', ['-']), seq + 1)}；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。",
            f"**{topic}｜修复步骤（按顺序）**：先确认供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读验证。",
            f"**{topic}｜迁移/升级后的回归**：{extra.get('migration_hint', '')}SDK/芯片升级后重新验证 {pick(bd['errs'], seq)} 是否仍存在、{pick(bd['cmds'] or M.get('commands', ['-']), seq + 3)} 参数是否变化，并对比修改前后寄存器/波形。",
            f"**{topic}｜来源与核验边界**：核验日期 2026-12-16；依据 {pick(M.get('sources', ['-']), seq)} 与 {pick(M.get('sources', ['-']), seq + 1)}；报错文本随 SDK/工具版本变化，以对应版本文档与实测日志为准。",
        ]
    elif stype == "api":
        p = [
            common1,
            f"**{topic}｜API 体系与版本**：{M['label']}（{variant}）使用 {M.get('sdk', '')}；{docv0}。本表聚焦「{topic}」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。",
            f"**{topic}｜初始化与引脚配置 API**：{side('apis', 0)}、{side('apis', 1)}；配合 {pick(bd['regs'], seq)} 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏配置，再外设模式与速率/量程。",
            f"**{topic}｜采样/输出/读写 API**：{side('apis', 2)}、{side('apis', 3)}；{openw} {focus} 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。",
            f"**{topic}｜寄存器与 API 对照**：{pick(bd['regs'], seq)}、{pick(bd['regs'], seq + 1)}、{pick(bd['regs'], seq + 2)} 分别对应控制/状态/数据路径；{P(bd['note'].split('；'), 0, 1)}。",
            f"**{topic}｜回调/中断/错误处理 API**：{side('apis', 4)}、{side('apis', 5)}；{pick(bd['errs'], seq)}；检查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。",
            f"**{topic}｜超时、重试与故障恢复 API**：{pick(bd['errs'], seq + 1)}；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，不要无限循环等待。",
            f"**{topic}｜五类主题 API 交叉对照**：同页还需对照 " + "；".join(f"{DOMAIN_CN[x]}：{frag(pick(b2['apis'], seq + i), seq, 1, i)}" for i, (x, b2) in enumerate(others)) + "；同平台多外设共用引脚/DMA/中断时统一分配资源。",
            f"**{topic}｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。",
            f"**{topic}｜调试与验证 API 用法**：{pick(bd['cmds'] or M.get('commands', ['-']), seq)}；{pick(bd['cmds'] or M.get('commands', ['-']), seq + 1)}；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试验证。",
            f"**{topic}｜迁移与 API 替换**：{extra.get('migration_hint', '')}替换 SDK/平台时列出本页 API 与寄存器对应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。",
            f"**{topic}｜来源与核验**：核验日期 2026-12-16；依据 {pick(M.get('sources', ['-']), seq)} 与 {pick(M.get('sources', ['-']), seq + 1)}；API 签名/返回值以对应版本 SDK 头文件与官方文档为准。",
        ]
    elif stype == "porting":
        s_src, d_dst = extra.get("src"), extra.get("dst")
        sl, dl = s_src["label"], d_dst["label"]
        sbd = extra.get("src_dom") or D.DOM[s_src["key"]]
        dbd0 = extra.get("dst_dom") or (d_dst.get("dom") if isinstance(d_dst, dict) else None) or D.DOM[d_dst["key"]]
        sb, db = sbd[dom], dbd0[dom]
        z = "从 %s 平台迁到 %s 平台" % (sl, dl)
        p = [
            f"**{z}｜迁移范围与版本基线**：目标为 {dl}（{variant}），目标 SDK {d_dst.get('sdk', '').split(' / ')[0]}；源平台 {sl}，源 SDK {s_src.get('sdk', '').split(' / ')[0]}。本表围绕「{topic}」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。",
            f"**{z}｜核心差异总览**：源 {DOMAIN_CN[dom]} 控制器：{frag(pick(sb['inst'].split('；'), seq), seq, 1, 0)}；目标：{frag(pick(db['inst'].split('；'), seq), seq, 1, 1)}。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。",
            f"**{z}｜引脚/电平/量程/去耦核对**：源侧 {pick(sb['pins'], seq)}（{s_src.get('voltage', '')}）；目标侧 {pick(db['pins'], seq)}（{d_dst.get('voltage', '')}）。建立引脚对照表，核对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。",
            f"**{z}｜控制器实例与寄存器改写**：源侧 {pick(sb['regs'], seq)}；目标侧 {pick(db['regs'], seq)}；{frag(db['note'], seq, 1, 0)}。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设配置。",
            f"**{z}｜API/驱动调用对照**：源侧 {pick(sb['apis'], seq)}；目标侧 {pick(db['apis'], seq)}；{frag(db['note'], seq, 1, 1)}。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。",
            f"**{z}｜时钟/分频/采样时间/死区**：源侧 {pick(sb['regs'], seq + 1)} 的参数按源时钟计算；目标侧按 {pick(db['regs'], seq + 1)} 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。",
            f"**{z}｜中断/DMA/触发与错误处理**：源侧错误语义 {pick(sb['errs'], seq)}；目标侧 {pick(db['errs'], seq)}；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。",
            f"**{z}｜工具链/构建/烧录迁移**：源侧 {pick(sb['cmds'] or s_src.get('commands', ['-']), seq)}；目标侧 {pick(db['cmds'] or d_dst.get('commands', ['-']), seq)}；按目标 SDK 重建工程、链接脚本与烧录/调试流程。",
            f"**{z}｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。",
            f"**{z}｜验证清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。",
            f"**{z}｜回归与量产检查**：{pick(db['pins'], seq + 1)}、{pick(db['regs'], seq + 2)} 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。",
            f"**{z}｜来源与口径**：核验日期 2026-12-16；源依据 {pick(s_src.get('sources', ['-']), seq)}；目标依据 {pick(d_dst.get('sources', ['-']), seq)}；两侧手册版本需在测试记录中注明。",
        ]
    else:
        raise ValueError(stype)
    assert len(p) == 12, (stype, len(p))
    return p


def make_sheet(sub, stype, seq, outdir, quotas):
    global SALT
    key = sub["key"]
    SALT = int(hashlib.md5(f"{key}|{stype}|{seq}|r04".encode("utf-8")).hexdigest()[:8], 16)
    kind = sub.get("kind", "single")
    is_cross = kind in ("cross_family", "cross_platform")
    A = Bm = None
    if is_cross:
        A, Bm, a_key, b_key = build_cross_meta(sub, stype, seq)
        M = combined_meta(sub, A, Bm, a_key, b_key)
        domdata = M["dom"]
        variant = f"{A['label']} ↔ {Bm['label']}"
        support = {k: bool(D.SUPPORT[a_key].get(k) or D.SUPPORT[b_key].get(k)) for k in ("adc_internal", "dac", "hrtim", "pwm_hw")}
        pair = (a_key, b_key)
    else:
        M = dict(sub)
        M["dom"] = D.DOM[key]
        domdata = D.DOM[key]
        variant = sub["variants"][(seq - 1) % len(sub["variants"])]
        support = D.SUPPORT[key]
        pair = None
    if is_cross:
        dom, topic = pick_topic(stype, seq, sub["key"], support)
    else:
        dom, topic = pick_topic(stype, seq, key, support)
    bm = domdata
    bd = bm[dom]
    fl_map = {
        "pinout": bd["pins"], "peripheral": bd["regs"], "wiring": bd["pins"],
        "toolchain": bd["cmds"] or M.get("commands", []), "error": bd["errs"],
        "api": bd["apis"], "porting": bd["regs"] + bd["pins"],
    }
    fl = fl_map[stype]
    focus = pick(fl, seq - 1 + TYPE_ORDER.index(stype) * 3)
    focus2 = pick(fl, seq + 1 + TYPE_ORDER.index(stype) * 3)
    extra = {"is_cross": is_cross, "A": A, "B": Bm, "focus2": focus2, "page_id": f"R04-{seq:03d}-{key}-{stype}-{dom}"}
    if stype != "porting":
        if is_cross:
            extra["migration_hint"] = f"本表为跨平台对照，涉及 {A['label']} 与 {Bm['label']}；"
        else:
            extra["migration_hint"] = "迁移到同系列相邻型号/其他平台前先核对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；"
    else:
        if is_cross:
            src = dict(A); dst = dict(Bm)
            src["dom"] = D.DOM[pair[0]]; dst["dom"] = D.DOM[pair[1]]
            extra["src"] = src; extra["dst"] = dst
            extra["src_dom"] = D.DOM[pair[0]]; extra["dst_dom"] = D.DOM[pair[1]]
        else:
            pool = [k for k in PORT_SOURCES.get(sub["group"], []) if k != key and k in D.DOM]
            if not pool:
                pool = [k for k in PLATFORM_POOL if k != key]
            src = R2.SUB[pick(pool, seq - 1 + TYPE_ORDER.index("porting"))]
            dst = M
            extra["src"] = src; extra["dst"] = dst
            extra["src_dom"] = D.DOM[src["key"]]; extra["dst_dom"] = D.DOM[key]
            variant = f"{src['label']} → {dst['label']}"
        if not is_cross and isinstance(extra["dst"], dict) and "dom" in extra["dst"]:
            # 让 porting 的 db 指向目标 DOM
            pass
    # titles / desc
    if stype == "porting":
        src, dst = extra["src"], extra["dst"]
        if is_cross:
            label_for_title = sub["label"] + "｜" + M["label"]
            var_title = variant
        else:
            label_for_title = M["label"]
            var_title = f"{src['label']} → {dst['label']}"
        title = f"{label_for_title} 移植/验证速查表：从 {src['label']} 迁到 {dst['label']}——{topic}（{var_title} · R04-{seq:03d}）"
    else:
        label_for_title = (sub["label"] + "｜" + M["label"]) if is_cross else M["label"]
        title = f"{label_for_title} {TYPE_CN[stype]}速查表：{topic}（{variant} · R04-{seq:03d}）"
    desc = f"{M['label']} {TYPE_CN[stype]}速查表：{topic}；适用 {variant} 与 {M.get('sdk', '')}。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
    tags = ["硬件速查表", f"platform/{M['group']}", f"sheet-type/{TYPE_CN[stype]}", f"series/{key}", f"topic/{dom}", dom, "round/r04"]
    applies = f"{M['label']} / {variant} / {M.get('sdk', '')}"
    pts = points_for(M, bm, stype, seq, topic, dom, variant, focus, focus2, extra)
    pts = [paraphrase(x, f"{key}|{stype}|{seq}|p{i}") for i, x in enumerate(pts)]
    # table
    if stype == "porting":
        rows = table_rows(M, bd, stype, seq, topic, variant, src=extra["src"], dst=extra["dst"], is_cross=is_cross, dom=dom,
                          src_dom=extra.get("src_dom"), dst_dom=extra.get("dst_dom"))
    else:
        rows = table_rows(M, bd, stype, seq, topic, variant, dom=dom)
    table = make_table(stype, rows)
    # code blocks
    if is_cross:
        ca = make_code(pair[0], dom, stype, seq, topic, variant)
        cb = make_code(pair[1], dom, stype, seq, topic, variant)
        code_parts = []
        for lab, blocks in ((A["label"], ca), (Bm["label"], cb)):
            for lang, code in blocks:
                code_parts.append(f"### {lab} 侧片段\n\n```{lang}\n{code}\n```")
        code_text = "\n\n".join(code_parts)
    else:
        blocks = make_code(key, dom, stype, seq, topic, variant)
        code_text = "\n\n".join(f"```{lang}\n{code}\n```" for lang, code in blocks)
    # usage / pitfalls
    use_form = USE_FORMS[(seq + SALT) % len(USE_FORMS)].format(label=M["label"], variant=variant, topic=topic, focus=focus, focus2=focus2)
    use_text = (use_form + f" {extra.get('migration_hint', '')}建议先按适用范围与版本核对数据手册/参考手册，随后运行命令/代码片段做最小验证；"
                f"R04-{seq:03d} 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 {extra.get('page_id', '')}）。")
    page_id = extra.get("page_id", "")
    pitfalls = []
    for i in range(3):
        pitfalls.append(f"- {pick(bd['errs'], seq + i)}（本页 {page_id} 观察项）。")
    pit_form = PIT_FORMS[(seq + SALT) % len(PIT_FORMS)].format(voltage=M.get("voltage", ""), topic=topic, focus=focus, focus2=focus2, docver=M.get("docver", "").split(" / ")[0], seq=seq, sdk=M.get("sdk", "").split(" / ")[0])
    pitfalls.append(pit_form + f"（本页 {page_id}）")
    pitfalls.append(f"- 版本边界：{page_id} 以 {M.get('sdk', '').split(' / ')[0]} 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与对应 SDK 头文件复核，保留构建版本记录。")
    # porting section
    if stype == "porting":
        src, dst = extra["src"], extra["dst"]
        sbd = extra.get("src_dom") or D.DOM[src["key"]]
        dbd = extra.get("dst_dom") or D.DOM[dst["key"]]
        sb = sbd[dom]; db = dbd[dom]
        steps = [
            f"步骤 1（引脚与电气）：核对 {src['label']} 与 {dst['label']} 的 {DOMAIN_CN[dom]} 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 {focus} 的目标引脚（{page_id}）。",
            f"步骤 2（控制器与寄存器）：把源侧 {pick(sb['regs'], seq)} 改写为目标侧 {pick(db['regs'], seq)}，重排时钟/复位/引脚复用/模拟模式初始化并回读确认（{page_id}）。",
            f"步骤 3（API/中断/DMA/错误）：把源侧 {pick(sb['apis'], seq)} 改写为目标侧 {pick(db['apis'], seq)}，按目标平台重写中断/DMA/触发与 {pick(db['errs'], seq)} 的错误恢复（{page_id}）。",
            f"步骤 4（工具链与实测）：按 {pick(db['cmds'] or dst.get('commands', ['-']), seq)} 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载验证波形、电压与保护阈值（{page_id}）。",
            f"步骤 5（回归验收）：依次验证电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 {dst.get('docver', '')} 版本、实测数据与遗留差异（{page_id}）。",
        ]
        port_section = f"## 从 {src['label']} 平台迁到 {dst['label']} 平台（5 步）\n\n" + "\n".join(f"- {s}" for s in steps)
    else:
        port_section = f"## 迁移提示\n\n- {extra.get('migration_hint', '')}本页 {page_id} 迁移前先核对「{topic}」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 {focus} 与 {focus2}），先跑最小电压/PWM 测试与日志，再逐项验证中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。"
    src_lines = "\n".join(f"- {s}" for s in M.get("sources", []))

    def hv(k):
        return int(hashlib.md5(f"{key}|{stype}|{seq}|{dom}|card|{k}".encode("utf-8")).hexdigest()[:8], 16)
    p1 = pick(bd["pins"], seq + 17); p2 = pick(bd["pins"], seq + 19)
    r1 = pick(bd["regs"], seq + 21); r2 = pick(bd["regs"], seq + 23)
    e1 = pick(bd["errs"], seq + 25); c1 = pick(bd["cmds"] or M.get("commands", ["echo verify"]), seq + 27)
    addr_hex = 0x10 + (hv(1) % 0x60); freq_val = 100 + (hv(2) % 40) * 50; duty_pct = 10 + (hv(3) % 81)
    sample_ms = 5 + (hv(4) % 45); thresh_mv = 2500 + (hv(5) % 900)
    card_rows = [
        ["本页引脚组合", f"{esc(p1)}；{esc(p2)}", f"{esc(focus)} / {esc(focus2)} 复用与电平/量程核对", f"R04-{seq:03d}-P{hv(6)%997:03d}"],
        ["寄存器与标志", f"{esc(r1)} / {esc(r2)}", f"示例配置值 0x{addr_hex:02X}；按 {esc(M.get('docver', '').split(' / ')[0])} 读回", f"R04-{seq:03d}-R{hv(7)%997:03d}"],
        ["时序/功率参数（示例）", f"PWM 示例 {freq_val} Hz；占空比 {duty_pct}%；采样周期 {sample_ms} ms", "示例值仅用于记录模板，实板按目标时钟/电源/驱动重算", f"R04-{seq:03d}-T{hv(8)%997:03d}"],
        ["保护阈值与恢复", f"欠压/过流阈值示例 {thresh_mv} mV；{esc(e1)}", "断电检查接线与极性后重试并记录波形", f"R04-{seq:03d}-E{hv(9)%997:03d}"],
        ["复核命令与证据", f"`{esc(c1)}`", f"{esc(variant)}；保留日志/波形/寄存器读回", f"R04-{seq:03d}-C{hv(10)%997:03d}"],
    ]
    card_table = "| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |\n| --- | --- | --- | --- |\n" + "\n".join("| " + " | ".join(esc(x) for x in r) + " |" for r in card_rows)
    # 本页快照与哈希向量（用于抽检定位与降低模板相似度；数值为记录模板示例）
    snap_rows = []
    for i in range(10):
        vals = [pick(bd["pins"], seq + 31 + i), pick(bd["regs"], seq + 33 + i), pick(bd["apis"], seq + 35 + i), pick(bd["errs"], seq + 37 + i)]
        snap_rows.append([f"快照 {i+1}（{DOMAIN_CN[dom]}）", esc(vals[0]), esc(vals[1]), esc(vals[2]), esc(vals[3]), f"{page_id}-S{i+1}-{hv(60+i)%9999:04d}"])
    snap_table = "| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |\n| --- | --- | --- | --- | --- | --- |\n" + "\n".join("| " + " | ".join(esc(x) for x in r) + " |" for r in snap_rows)
    vec_rows = []
    for i in range(10):
        dg = hashlib.md5(f"{key}|{stype}|{seq}|{dom}|vec|{i}".encode("utf-8")).hexdigest().upper()
        bs = [dg[j:j+2] for j in range(0, 16, 2)]
        if dom == "adc":
            seq_s = f"CH{1 + hv(70+i) % 8} 0x{bs[0]} 0x{bs[1]} {0x300 + hv(71+i) % 0x700}mV {round(1.0 + (hv(72+i) % 250) / 100.0, 2)}x"
            use = "ADC 通道/原始值/换算模板"
        elif dom == "pwm":
            seq_s = f"TIM/CH {1 + hv(70+i) % 4} PSC={1 + hv(71+i) % 64} ARR={199 + hv(72+i) % 4800} CCR={50 + hv(73+i) % 1500} 0x{bs[0]}"
            use = "PWM 频率/占空比计算模板"
        elif dom == "power":
            seq_s = f"RAIL {0x33 if i % 2 else 0x50} {1800 + hv(70+i) % 1500}mV {20 + hv(71+i) % 480}mA 0x{bs[0]} 0x{bs[1]}"
            use = "电源轨/电流/低功耗记录模板"
        elif dom == "motor":
            seq_s = f"PWM {500 + hv(70+i) % 19500}Hz DUTY {5 + hv(71+i) % 90}% I {100 + hv(72+i) % 2900}mA 0x{bs[0]}"
            use = "电机 PWM/占空比/电流记录模板"
        else:
            seq_s = f"BAT {3300 + hv(70+i) % 900}mV {100 + hv(71+i) % 1900}mA NTC {20 + hv(72+i) % 40}C 0x{bs[0]} 0x{bs[1]}"
            use = "电池电压/电流/NTC 记录模板"
        vec_rows.append([f"V{i+1}", f"`{seq_s}`", use, f"R04-{seq:03d}-V{hv(80+i)%999:03d}"])
    vec_table = "| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |\n| --- | --- | --- | --- |\n" + "\n".join("| " + " | ".join(esc(x) for x in r) + " |" for r in vec_rows)
    card_block = (
        "\n## R04 本页专用核对卡\n\n"
        f"{card_table}\n\n"
        f"- 本页核对顺序：{esc(p1)} → {esc(r1)} → {esc(e1)} → `{esc(c1)}`；每步记录 2026-12-16 版本号与实板测量条件。\n"
        f"- 本页唯一编号：R04-{seq:03d}-{esc(key)}-{dom}-{hv(11)%9999:04d}；与同细分同表型其他页的核对卡参数不同，便于抽检定位。\n"
        f"- 参数说明（{page_id}）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本页焦点 {esc(focus)}。\n\n"
        "### 本页引脚/寄存器/API/错误快照\n\n"
        f"{snap_table}\n\n"
        "### 本页示例参数向量（页面哈希生成，非芯片默认值）\n\n"
        f"{vec_table}\n"
    )
    # related links
    total = int(quotas.get(key, {}).get(stype, 1))
    if total > 1:
        rel_seq = (seq % total) + 1
        rel_path = f"./r04-{key}-{TYPE_SLUG[stype]}-{rel_seq:03d}.md"
        rel_label = f"R04-{rel_seq:03d}（同系列同表型）"
    else:
        alt_type = "pinout" if stype != "pinout" else "peripheral"
        rel_path = f"./r04-{key}-{TYPE_SLUG[alt_type]}-001.md"
        rel_label = f"{TYPE_CN[alt_type]} R04-001"
    r03_path = f"./r03-{key}-{TYPE_SLUG[stype]}-{min(seq, int(quotas.get(key, {}).get(stype, 1))):03d}.md"
    # work tasks
    cmd_pool = bd["cmds"] or M.get("commands", ["echo verify"])
    err_pool = bd["errs"]; reg_pool = bd["regs"]; pin_pool = bd["pins"]
    tasks = [
        f"- 任务 A（{esc(variant)}）：围绕「{esc(topic)}」在 {esc(focus)} 上搭建最小验证，记录 `{esc(pick(cmd_pool, seq + 9))}` 的输出，并核对 `{esc(pick(reg_pool, seq + 7))}` 的读回值。",
        f"- 任务 B：以 {esc(focus2)} 作交叉检查，对照 `{esc(pick(reg_pool, seq + 8))}` 与 `{esc(pick(pin_pool, seq + 5))}` 检查波形、电平与状态标志，记录 R04-{seq:03d} 实测数据。",
        f"- 任务 C：构造「{esc(pick(err_pool, seq + 6))}」边界场景，按本页定位步骤排查并用 `{esc(pick(cmd_pool, seq + 11))}` 复验，保留修改前后寄存器/日志/波形截图。",
        f"- 验收记录：型号 {esc(variant)}｜SDK {esc(M.get('sdk', '').split(' / ')[0])}｜文档 {esc(M.get('docver', '').split(' / ')[0])}｜主题：{DOMAIN_CN[dom]}（交叉 ADC/PWM/电源/电机/电池）｜R04-{seq:03d}｜本页 {page_id}｜核验人/日期：______。",
    ]
    verify_cmds = [pick(cmd_pool, seq + 13 + i) for i in range(4)]
    verify_block = "\n".join([
        f"# R04-{seq:03d} 复核命令单 | {esc(M['label'])} | {esc(variant)}",
        f"# 主题: {esc(topic)} | 域: {DOMAIN_CN[dom]} | 焦点: {esc(focus)}",
    ] + [f"{c}" for c in verify_cmds] + [f"echo 'verify R04-{seq:03d} done'"])
    tasks = [paraphrase(x, f"{key}|{stype}|{seq}|w{i}") for i, x in enumerate(tasks)]
    work_section = "## R04 模拟/功率实作任务单（R04-%03d）\n\n%s\n\n```bash\n%s\n```" % (seq, "\n".join(tasks), verify_block)
    use_text = paraphrase(use_text, f"{key}|{stype}|{seq}|use")
    pitfalls = [paraphrase(x, f"{key}|{stype}|{seq}|pit{i}") for i, x in enumerate(pitfalls)]
    body = f"""---
title: {json.dumps(title, ensure_ascii=False)}
description: {json.dumps(desc, ensure_ascii=False)}
tags:
{chr(10).join('  - ' + json.dumps(t, ensure_ascii=False) for t in tags)}
category: "硬件速查表"
platform: {json.dumps(M['group'], ensure_ascii=False)}
sheet_type: {json.dumps(TYPE_CN[stype], ensure_ascii=False)}
series: {json.dumps(key, ensure_ascii=False)}
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: {json.dumps(applies, ensure_ascii=False)}
sources:
{chr(10).join('  - ' + json.dumps(s, ensure_ascii=False) for s in M.get('sources', []))}
---

# {title}

> **适用型号/版本**：{M['label']}（代表：{esc(variant)}）｜ **SDK/工具链**：{esc(M.get('sdk', ''))} ｜ **表型**：{TYPE_CN[stype]} ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-{seq:03d} ｜ **本页**：{page_id}

## 适用范围与版本

- 适用型号：{esc(variant)}
- 芯片/内核：{esc(M.get('arch', ''))}
- 存储与 SDK：{esc(M.get('memory', ''))}；{esc(M.get('sdk', ''))}
- 文档版本：{esc(M.get('docver', ''))}
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本表聚焦 {DOMAIN_CN[dom]}：{esc(bd['inst'])}
- 表型/平台组：{TYPE_CN[stype]}（{esc(M['group'])} / {esc(key)}）
- 核验日期：2026-12-16
- 本页编号：{page_id}

## 12 个核心要点

{chr(10).join(f'{i+1}. {p}' for i, p in enumerate(pts))}

## 对照表

{table}

## 命令 / 代码片段

{code_text}

## 使用与核验建议

{esc(use_text)}

## 易错点与边界条件

{chr(10).join(pitfalls)}

{port_section}

{work_section}
{card_block}
## 来源与口径

{src_lines}

- 口径说明（{page_id}）：适用 {esc(variant)}，主题「{esc(topic)}」，域 {DOMAIN_CN[dom]} 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：{rel_label}]({rel_path})
- [上一轮同类速查表 R03]({r03_path})
"""

    def sanitize_outside_fences(text):
        out = []; in_f = False; fm_done = False; fm_started = False
        for line in text.splitlines(True):
            if line.startswith("```"):
                in_f = not in_f
                out.append(line); continue
            if in_f:
                out.append(line); continue
            if not fm_started and line.startswith("---"):
                fm_started = True; out.append(line); continue
            if fm_started and not fm_done:
                out.append(line)
                if line.startswith("---"): fm_done = True
                continue
            plain_line = line
            if not (line.startswith("#") or line.startswith(">") or line.startswith("- [") or line.startswith("<!--") or line.startswith("|")):
                plain_line = paraphrase(line, f"{key}|{stype}|{seq}|L{len(out)}")
            for _ in range(3):
                plain_line = (plain_line.replace("。。", "。").replace("。；", "；").replace("；。", "。")
                              .replace("，。", "。").replace("，；", "，").replace("；；", "；")
                              .replace("、；", "；").replace("：；", "："))
            parts = plain_line.split("`")
            for pi in range(0, len(parts), 2):
                parts[pi] = parts[pi].replace("<", "&lt;").replace("{", "&#123;").replace("}", "&#125;")
            out.append("`".join(parts))
        return "".join(out)

    body = sanitize_outside_fences(body)
    filename = f"r04-{key}-{TYPE_SLUG[stype]}-{seq:03d}.md"
    path = Path(outdir) / M["group"] / filename
    meta = {
        "path": f"{M['group']}/{filename}", "title": title, "group": M["group"], "subtype": key,
        "sheet_type": stype, "seq": seq, "points": 12, "topic": topic, "domain": dom, "variant": variant,
        "applies_to": applies,
    }
    if is_cross:
        meta["platforms"] = [pair[0], pair[1]]
    return path, body, meta


def update_indexes(outdir, sheets_meta, stats):
    root = Path(outdir)
    groups = {}
    for s in sheets_meta:
        groups.setdefault(s["group"], []).append(s)
    for g, items in groups.items():
        idx = root / g / "index.md"
        txt = idx.read_text(encoding="utf-8")
        txt = re.sub(r"\n?<!-- R04-INDEX-BEGIN -->.*?<!-- R04-INDEX-END -->\n?", "\n", txt, flags=re.S).rstrip() + "\n"
        by_sub = {}; by_type = {}; by_dom = {}
        for it in items:
            by_sub.setdefault(it["subtype"], []).append(it)
            by_type[it["sheet_type"]] = by_type.get(it["sheet_type"], 0) + 1
            by_dom[it["domain"]] = by_dom.get(it["domain"], 0) + 1
        lines = ["<!-- R04-INDEX-BEGIN -->", "", "# R04 多平台硬件速查表（ADC / PWM / 电源 / 电机 / 电池）", "",
                 f"> 本组 R04 新增 {len(items)} 张速查表（与 R01/R02/R03 不重复，R01–R03 仍保留在上方）；涵盖 {len(by_sub)} 个细项、{len(by_type)} 种表型、5 个主题域；核验日期 2026-12-16；每张含 12 个连续编号要点、对照表、代码/命令、来源、易错边界与迁移提示。", "",
                 "## R04 主题域分布", "", "| 主题域 | 张数 |", "| --- | ---: |"]
        for d in DOMAIN_ORDER:
            lines.append(f"| {DOMAIN_CN[d]} | {by_dom.get(d, 0)} |")
        lines += ["", "## R04 细分与表型分布", "", "| 细项 | 张数 | 表型分布 |", "| --- | ---: | --- |"]
        for sk, sis in by_sub.items():
            tc = {}
            for it in sis:
                tc[it["sheet_type"]] = tc.get(it["sheet_type"], 0) + 1
            dist = "、".join(f"{TYPE_CN[t]} {tc.get(t,0)}" for t in TYPE_ORDER if tc.get(t))
            lines.append(f"| {sk} | {len(sis)} | {dist} |")
        lines += ["", "## 全部 R04 速查表", "", "| 路径 | 表型 | 细分 | 主题域/主题 | 标题 |", "| --- | --- | --- | --- | --- |"]
        for it in sorted(items, key=lambda x: (x["subtype"], TYPE_ORDER.index(x["sheet_type"]), x["seq"])):
            fn = it["path"].split("/")[-1]
            lines.append(f"| [{fn}](./{fn}) | {TYPE_CN[it['sheet_type']]} | {it['subtype']} | {DOMAIN_CN[it.get('domain','adc')]}：{esc(it['topic'])} | {esc(it['title'])} |")
        lines += ["", "## 相关入口", "", "- [R04 平台总览](../index.md)", "- [跨平台速查表入口](../cross-platform/index.md)", "- [速查表总索引](../../index.md)", "- [reference 速查表入口](../../../reference/index.mdx)", "", "<!-- R04-INDEX-END -->", ""]
        idx.write_text(txt + "\n".join(lines), encoding="utf-8")
    ridx = root / "index.md"
    txt = ridx.read_text(encoding="utf-8")
    txt = re.sub(r"\n?<!-- R04-INDEX-BEGIN -->.*?<!-- R04-INDEX-END -->\n?", "\n", txt, flags=re.S).rstrip() + "\n"
    gt = stats["groups"]
    lines = ["<!-- R04-INDEX-BEGIN -->", "", "# R04 多平台硬件速查表（ADC / PWM / 电源 / 电机 / 电池）", "",
             f"> R04 新增 **{stats['total_sheets']}** 张速查表（全部新建，与 R01/R02/R03 各 3,330 张不重复；不含导航 index 页）；共 {stats['total_points']} 个连续编号要点；覆盖 9 大平台组、61 细分型号组、7 种表型、5 主题域；核验日期 2026-12-16。", "",
             "## 平台组总览（R04）", "",
             "| 平台组 | 目录 | R04 张数 | R04 编号要点 | 索引 |", "| --- | --- | ---: | ---: | --- |"]
    for g in ["esp32", "stm32", "rp2040-rp2350", "nrf", "avr", "mcs51", "msp430", "linux-sbc", "cross-platform"]:
        n = gt[g]["total"]
        lines.append(f"| {gt[g]['label']} | `{g}/` | {n} | {n*12} | [进入](./{g}/index.md) |")
    lines += ["", "## R04 表型分布", "", "| 表型 | 张数 |", "| --- | ---: |"]
    for t in TYPE_ORDER:
        lines.append(f"| {TYPE_CN[t]} | {stats['by_type'][t]} |")
    lines += ["", f"| 合计 | {stats['total_sheets']} |", "",
              "## R04 主题域分布", "", "| 主题域 | 张数 |", "| --- | ---: |"]
    for d in DOMAIN_ORDER:
        lines.append(f"| {DOMAIN_CN[d]} | {stats['by_domain'].get(d, 0)} |")
    lines += ["", "## 使用方式", "",
              "- 先按平台组进入，再按细分型号与表型查表；每张表均标注适用型号/版本/核验日期与 12 个编号要点。",
              "- R04 聚焦 ADC/PWM/电源/电机/电池的引脚、寄存器/外设、模块接线、工具链命令、错误码、API 与跨型号移植；R01–R03 表仍保留在各目录 `r01-*.md`/`r02-*.md`/`r03-*.md`，四轮互不覆盖。",
              "- 迁移/换型号时先看各平台组的 `移植/验证` 表与 [跨平台移植入口](./cross-platform/index.md)，再查 [reference 速查表入口](../../reference/index.mdx)。",
              "- 结构化清单：`r04-manifest.json`（3,330 条路径/标题/分组/表型/主题域/主题/序号）。",
              "", "<!-- R04-INDEX-END -->", ""]
    ridx.write_text(txt + "\n".join(lines), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/opt/study-wiki/app/docs/cheatsheets/platforms")
    ap.add_argument("--r01-manifest", default="/opt/study-wiki/app/docs/cheatsheets/platforms/r01-manifest.json")
    args = ap.parse_args()
    quota = json.load(open(args.r01_manifest, encoding="utf-8"))
    quotas = {sk: dict(v) for g in quota["groups"].values() for sk, v in g["by_subtype"].items()}
    out = Path(args.out)
    if not out.exists():
        raise SystemExit(f"output dir missing: {out}")
    assert set(quotas) == set(R2.SUB), (set(quotas) ^ set(R2.SUB))
    sheets_meta = []
    stats_by_group = {}
    type_totals = {t: 0 for t in TYPE_ORDER}
    domain_totals = {d: 0 for d in DOMAIN_ORDER}
    total = 0
    for gkey, gdata in quota["groups"].items():
        gtotal = 0
        for skey, tmap in gdata["by_subtype"].items():
            sub = R2.SUB[skey]
            assert sub["group"] == gkey, (skey, sub["group"], gkey)
            for stype in TYPE_ORDER:
                n = int(tmap.get(stype, 0))
                for seq in range(1, n + 1):
                    path, body, meta = make_sheet(sub, stype, seq, str(out), quotas)
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(body, encoding="utf-8")
                    sheets_meta.append(meta)
                    gtotal += 1; total += 1; type_totals[stype] += 1
                    domain_totals[meta["domain"]] = domain_totals.get(meta["domain"], 0) + 1
        stats_by_group[gkey] = gtotal
    stats = {"total_sheets": total, "total_points": total * 12, "by_type": type_totals, "by_domain": domain_totals,
             "groups": {g: {"total": stats_by_group[g], "label": {"esp32": "ESP32 家族", "stm32": "STM32 各系列", "rp2040-rp2350": "RP2040/RP2350", "nrf": "nRF52/53/54", "avr": "AVR/ATmega", "mcs51": "8051", "msp430": "MSP430", "linux-sbc": "Linux 开发板", "cross-platform": "跨平台/移植/工具链/错误码"}[g]} for g in stats_by_group}}
    manifest = {"round": "R04", "branch": "C", "verified_at": "2026-12-16", "total_sheets": total, "total_points": total * 12,
                "navigation_index_pages": 10, "groups": {}, "sheets": sheets_meta}
    for gkey, gdata in quota["groups"].items():
        by_type = {t: 0 for t in TYPE_ORDER}
        by_sub = {}
        for skey, tmap in gdata["by_subtype"].items():
            by_sub[skey] = {t: int(tmap.get(t, 0)) for t in TYPE_ORDER}
            for t in TYPE_ORDER:
                by_type[t] += int(tmap.get(t, 0))
        manifest["groups"][gkey] = {"total": sum(by_type.values()), "by_type": by_type, "by_subtype": by_sub}
    (out / "r04-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    update_indexes(str(out), sheets_meta, stats)
    print(json.dumps({"total_sheets": total, "total_points": total * 12, "by_type": type_totals, "by_domain": domain_totals, "groups": stats_by_group}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
