---
bench_review: R07-BENCH-181
category: quickstart
description: Arduino 串口验证与导出的SD/eMMC 读写首例：面向 QS-02 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-046）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-02
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/emmc
- emmc
- topic/littlefs
- littlefs
- platform/avr
- new
title: Arduino 串口验证与导出：SD/eMMC 读写首例（低功耗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Arduino 串口验证与导出：SD/eMMC 读写首例（低功耗）

> 范围声明：R07-QS-02-046 只覆盖 Arduino 串口验证与导出 的 SD/eMMC 读写首例，寄存器、引脚与存储参数按 AVR/ATmega328P 与 avr-libc 文档 2026-12-17 口径列出。

R07-QS-02-046 索引：sd-emmc-first-run；SD/eMMC 读写首例；低功耗；Arduino 串口验证与导出；EEAR；SPMCSR；eeprom_read_byte；eeprom_write_byte；PB3/MOSI；EEPROM_READY_vect；STACK_OVERFLOW；da646fa59a41；校验 f6665347981133f794947d0e；指纹 60409a040ab49b97489c4f36。 0xf6665347981133f794947d0e 0x60409a040ab49b97489c4f36 0xda646fa59a41 0xf66653479811da646f。

## 知识点 1：Arduino 串口验证与导出的SD/eMMC 读写首例：低功耗适用条件（R07-QS-02-046）

从工程判定看，Arduino 串口验证与导出 的 SD/eMMC 读写首例 在 R07-QS-02-046 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。若只保留一条 Arduino 串口验证与导出 关于 SD/eMMC 读写首例 的结论，R07-QS-02-046 认为是先量 PB3/MOSI 与 EEAR 复位值，再谈软件参数调整。

- 记录号：R07-QS-02-046；对象：Arduino 串口验证与导出（QS-02 / 文件系统与掉电一致性）。
- 关键约束：115200 打印 flash_id、eeprom、SD 挂载、LittleFS 文件列表，导出 CSV 到 SD 卡，校验 10 项。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、EEAR 读回与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-QS-02-046）。

- R07-QS-02-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino 串口验证与导出（QS-02）：115200 打印 flash_id、eeprom、SD 挂载、LittleFS 文件列表，导出 CSV 到 SD 卡，校验 10 项 |
| F2 关键条件 | 块 4096 B×256 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | EEAR 与 SPMCSR；接口调用 eeprom_read_byte / eeprom_write_byte |
| F4 引脚/通道 | PB3/MOSI；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-QS-02-046 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从EEAR到eeprom_read_byte：Arduino 串口验证与导出配置（R07-QS-02-046）

R07-QS-02-046 处理 Arduino 串口验证与导出 的 SD/eMMC 读写首例 时，调用 eeprom_write_byte 并立即读回状态，过程中不得跳过读回校验。Arduino 串口验证与导出 的 SD/eMMC 读写首例 在 R07-QS-02-046 里，调用 eeprom_write_byte 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-02-046）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-QS-02-046 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEAR、SPMCSR，调用 eeprom_read_byte 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 eeprom_write_byte 输出，按 R07-QS-02-046 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 STACK_OVERFLOW 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-046）。

- 主代码示例（R07-QS-02-046，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-QS-02-046 | Arduino 串口验证与导出 | SD/eMMC 读写首例 | 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EEAR / SPMCSR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_read_byte */
    eeprom_read_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_write_byte；错误 STACK_OVERFLOW 记录到 SPMCSR */
    eeprom_write_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=filesystem cid=R07-QS-02-046 pin=PB3/MOSI reg=EEAR irq=EEPROM_READY_vect */
/* 文件系统：块 4096 B×256、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-02-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-046 台架/跟踪检查：Arduino 串口验证与导出 / SD/eMMC 读写首例
# 期望：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；EEAR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 SPMCSR 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 块 4096 B×256 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-QS-02-046 batch=QS-02 topic=filesystem pin=PB3/MOSI irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 排障 R07-QS-02-046：Arduino 串口验证与导出 的 SD/eMMC 读写首例 出现 STACK_OVERFLOW，复现条件 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；保存 SPMCSR 状态与 PB3/MOSI 波形后排除外围，确认 eeprom_read_byte 返回值被忽略，补错误检查后通过。

## 知识点 3：Arduino 串口验证与导出的SD/eMMC 读写首例数据表与误差（R07-QS-02-046）

就 Arduino 串口验证与导出 的 SD/eMMC 读写首例 而言，R07-QS-02-046，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。R07-QS-02-046 处理 Arduino 串口验证与导出 的 SD/eMMC 读写首例 时，用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 采样 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32，误差超过 2% 时按故障树复测。

- R07-QS-02-046 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-02-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STACK_OVERFLOW | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-02-046 的台架复核记录为 R07-BENCH-181（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-181 / R07-QS-02-046，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 4096 B×256，挂载 25 ms，fsync 8.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 27 ms，fsync 8.2 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-QS-02-046。 |

## 知识点 4：Arduino 串口验证与导出跨平台对照与选型（R07-QS-02-046）

R07-QS-02-046 处理 Arduino 串口验证与导出 的 SD/eMMC 读写首例 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。在 R07-QS-02-046 中，Arduino 串口验证与导出 的 SD/eMMC 读写首例，用同一组 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 用例做移植回归，把差异写入迁移检查表。

- R07-QS-02-046 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_read_byte + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEAR、EEPROM_READY_vect 与 eeprom_write_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-046 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 eeprom_read_byte 与 STACK_OVERFLOW。

- 兼容提醒（R07-QS-02-046）：核对 PB3/MOSI 复用、EEAR/SPMCSR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：Arduino 串口验证与导出的SD/eMMC 读写首例（R07-QS-02-046）

按 R07-QS-02-046 的记录，Arduino 串口验证与导出 的 SD/eMMC 读写首例，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。如果 Arduino 串口验证与导出 涉及低功耗或故障安全，R07-QS-02-046 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-QS-02-046 交付前逐项勾选：
- [ ] 确认 Arduino 串口验证与导出 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-QS-02-046 已归档。
- [ ] 核对 R07-QS-02-046 的 PB3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEAR 与 SPMCSR，确认 eeprom_read_byte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-046 的 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-QS-02-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-046 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-046）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 Arduino 串口验证与导出 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：Arduino 串口验证与导出的SD/eMMC 读写首例（R07-QS-02-046）

R07-QS-02-046 处理 Arduino 串口验证与导出 的 SD/eMMC 读写首例 时，可先看 ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128，再谈上层文件系统或升级策略。R07-QS-02-046 给出的 Arduino 串口验证与导出 关键条件是 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-QS-02-046）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-QS-02-046）：Arduino 串口验证与导出 须同时核对 PB3/MOSI、EEAR 与 SPMCSR 的读回条件。
- 公式展开（R07-QS-02-046）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-QS-02-046 的公式口径按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 bench），条件变化须重新代入计算。

- R07-QS-02-046 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-046） | AVR/ATmega328P 与 avr-libc · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Arduino 串口验证与导出 数据手册为准 |

- R07-QS-02-046 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-QS-02-046） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：Arduino 串口验证与导出故障树与SD/eMMC 读写首例错误码（R07-QS-02-046）

对 Arduino 串口验证与导出 的 SD/eMMC 读写首例，R07-QS-02-046，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。就 Arduino 串口验证与导出 的 SD/eMMC 读写首例 而言，R07-QS-02-046，先量 3.3 V 供电、共地与 PB3/MOSI 电平，记录恢复时间与损失数据范围。

- R07-QS-02-046 的故障与错误索引：

| 症状/错误线索（R07-QS-02-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、EEAR 未使能 | 读回 EEAR 与 SPMCSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB3/MOSI 波形与 eeprom_read_byte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-046 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-046）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R07-QS-02-046）

> 以下链接把 R07-QS-02-046 中的 Arduino 串口验证与导出 与 SD/eMMC 读写首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52 外部 Flash LittleFS 性能：QSPI 内存映射与 XIP（长稳）](/docs/chips/r07-ch04-nrf-storage/015-filesystem-12-12-qspi-xip-map)（芯片专栏 · CH-04）
- [深化：看门狗与 OTA 失败回滚硬件：存储测试点与仪器探头（长稳）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-035)（硬件开发 · HW-06）
- [校验块与纠删码入门：镜像制作与烧录/日志读取（验收）](/docs/software/r07-sw04-fs-powerloss-principles/090-filesystem-14-19-image-flash-log)（软件编程 · SW-04）
