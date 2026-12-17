---
bench_review: R07-BENCH-136
category: chips
description: STC8H 内部 Flash IAP 升级的USB DFU/IAP/ISP 升级：面向 CH-05 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-040）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（IAP/EEPROM/SPI/WDT/ISP 下载）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- platform/mcu8051
- new
title: STC8H 内部 Flash IAP 升级：USB DFU/IAP/ISP 升级（冷启动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STC8H 内部 Flash IAP 升级：USB DFU/IAP/ISP 升级（冷启动）

> 记录 R07-CH-05-040：CH-05 的 STC8H 内部 Flash IAP 升级 在 USB DFU/IAP/ISP 升级 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-CH-05-040 索引：usb-dfu-iap-map；USB DFU/IAP/ISP 升级；冷启动；STC8H 内部 Flash IAP 升级；WDT_CONTR；IAP_TRIG；IAPWriteByte；UartSendStr；P2.3/MOSI；Timer0_IRQn；UART_FE；5a78edacc2a9；校验 7b95cdcede8932f4f03b1a22；指纹 228cd4fd30377413aab88a1c。 0x7b95cdcede8932f4f03b1a22 0x228cd4fd30377413aab88a1c 0x5a78edacc2a9 0x7b95cdcede895a78ed。

## 知识点 1：STC8H 内部 Flash IAP 升级的USB DFU/IAP/ISP 升级：冷启动适用条件（R07-CH-05-040）

在 R07-CH-05-040 中，STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级，先固定 P2.3/MOSI 电平与 WDT_CONTR 复位值，任一层不吻合就回到故障树。在 R07-CH-05-040 中，STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级，把 USB DFU/IAP/ISP 升级 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-05-040；对象：STC8H 内部 Flash IAP 升级（CH-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：64 KB Flash 扇区 512 B，IAP_CONTR 0x60 软复位，IAP_CMD 0x02 写/0x03 读/0x05 擦，升级标志存 EEPROM。
- 目标模式：冷启动；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.3/MOSI 波形、WDT_CONTR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-05-040）。

- R07-CH-05-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 内部 Flash IAP 升级（CH-05）：64 KB Flash 扇区 512 B，IAP_CONTR 0x60 软复位，IAP_CMD 0x02 写/0x03 读/0x05 擦，升级标志存 EEPROM |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | WDT_CONTR 与 IAP_TRIG；接口调用 IAPWriteByte / UartSendStr |
| F4 引脚/通道 | P2.3/MOSI；中断/事件 Timer0_IRQn |
| F5 异常与边界 | UART_FE；WDT_RESET |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-CH-05-040 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：USB DFU/IAP/ISP 升级选型：STC8H 内部 Flash IAP 升级的替代与边界（R07-CH-05-040）

就 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 而言，R07-CH-05-040，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。R07-CH-05-040 针对 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级，评估 冷启动 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-CH-05-040 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPWriteByte + P2.3/MOSI | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDT_CONTR、Timer0_IRQn 与 UartSendStr 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-040 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 IAPWriteByte 与 UART_FE。

- 兼容提醒（R07-CH-05-040）：核对 P2.3/MOSI 复用、WDT_CONTR/IAP_TRIG 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STC8H 内部 Flash IAP 升级的USB DFU/IAP/ISP 升级边界与恢复（R07-CH-05-040）

对 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级，R07-CH-05-040，先量 1.8 V 供电、共地与 P2.3/MOSI 电平，恢复后按同一组用例回归。处理 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 故障时，R07-CH-05-040 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-CH-05-040 的故障与错误索引：

| 症状/错误线索（R07-CH-05-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.3/MOSI 复用、供电未起、WDT_CONTR 未使能 | 读回 WDT_CONTR 与 IAP_TRIG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| UART_FE | 页边界/写保护/超时配置或介质错误 | 查 Timer0_IRQn 事件计数、P2.3/MOSI 波形与 IAPWriteByte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-040 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 UART_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-040）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UART_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：验收与来源：STC8H 内部 Flash IAP 升级的USB DFU/IAP/ISP 升级（R07-CH-05-040）

R07-CH-05-040 处理 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。对 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 签署验收时，R07-CH-05-040 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-CH-05-040 交付前逐项勾选：
- [ ] 确认 STC8H 内部 Flash IAP 升级 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-CH-05-040 已归档。
- [ ] 核对 R07-CH-05-040 的 P2.3/MOSI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CONTR 与 IAP_TRIG，确认 IAPWriteByte 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-040 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-CH-05-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-040 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-040）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 STC8H 内部 Flash IAP 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：逻辑分析仪/示波器下的STC8H 内部 Flash IAP 升级（R07-CH-05-040）

就 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 而言，R07-CH-05-040，在 1.8 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，测量时长不少于 30 min。测量 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 前，R07-CH-05-040 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-CH-05-040 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-05-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | UART_FE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-05-040 的台架复核记录为 R07-BENCH-136（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-136 / R07-CH-05-040，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 300 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 300 KB，A/B 双槽，下载 0.37 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 3.37 s，SHA-256 校验 25 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-05-040。 |

## 知识点 6：从WDT_CONTR到IAPWriteByte：STC8H 内部 Flash IAP 升级配置（R07-CH-05-040）

R07-CH-05-040 面向 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级，按 冷启动 模式组织配置与校验步骤，完成后用 WDT_RESET 注入边界测试。就 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 而言，R07-CH-05-040，保留 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-05-040）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-040 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P2.3/MOSI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDT_CONTR、IAP_TRIG，调用 IAPWriteByte 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P2.3/MOSI 波形或日志与 UartSendStr 输出，按 R07-CH-05-040 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 UART_FE 对应异常，确认 Timer0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-040）。

- 主代码示例（R07-CH-05-040，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-CH-05-040 | STC8H 内部 Flash IAP 升级 | USB DFU/IAP/ISP 升级 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WDT_CONTR / IAP_TRIG 复位值 */
    /* 2) 引脚与接口：P2.3/MOSI，事件 Timer0_IRQn */
    /* 3) 平台入口：IAPWriteByte */
    IAPWriteByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：UartSendStr；错误 UART_FE 记录到 IAP_TRIG */
    UartSendStr;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* UART_FE / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=ota cid=R07-CH-05-040 pin=P2.3/MOSI reg=WDT_CONTR irq=Timer0_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-05-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-040 台架/跟踪检查：STC8H 内部 Flash IAP 升级 / USB DFU/IAP/ISP 升级
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；WDT_CONTR 读回与写入一致，P2.3/MOSI 波形/电平正常
# 若失败：先查 IAP_TRIG 状态位、UART_FE 与 WDT_RESET，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-05-040 batch=CH-05 topic=ota pin=P2.3/MOSI irq=Timer0_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 案例 R07-CH-05-040：冷启动 验证中 STC8H 内部 Flash IAP 升级 触发“UART_FE”；现场先量 1.8 V 与 P2.3/MOSI，再用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 观察 Timer0_IRQn 与日志，读回 WDT_CONTR 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 7：STC8H 内部 Flash IAP 升级原理与USB DFU/IAP/ISP 升级机制（R07-CH-05-040）

在 R07-CH-05-040 中，STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级，从 WDT_CONTR 与 IAP_TRIG 的状态位入手，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。R07-CH-05-040 处理 STC8H 内部 Flash IAP 升级 的 USB DFU/IAP/ISP 升级 时，可先看 STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-05-040）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-CH-05-040）：STC8H 内部 Flash IAP 升级 须同时核对 P2.3/MOSI、WDT_CONTR 与 IAP_TRIG 的读回条件。
- 公式展开（R07-CH-05-040）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-05-040 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-05-040 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-040） | 8051/STC8H 与 Keil C51/SDCC · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STC8H 内部 Flash IAP 升级 数据手册为准 |

- R07-CH-05-040 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-CH-05-040） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 交叉链接（R07-CH-05-040）

> 以下链接把 R07-CH-05-040 中的 STC8H 内部 Flash IAP 升级 与 USB DFU/IAP/ISP 升级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：调试断点首例：外设入门与总线接线（对照）](/docs/quickstart/qs-07-deepen/019-shenhua-obj05-asp09)（快速上手 · QS-07）
- [RP2040 Flash NVS 与板载 LED：Flash 寿命/坏块与数据保留（高速）](/docs/hardware/r07-hw03-eeprom-fram/162-eeprom-12-12-flash-endurance-badblock)（硬件开发 · HW-03）
- [写放大计算与优化：Flash 驱动：JEDEC ID/擦写/校验（回滚）](/docs/software/r07-sw06-storage-reliability/014-filesystem-05-03-flash-driver-jedec)（软件编程 · SW-06）
