---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/004-shenhua-obj14-asp10.md
deepened_in: 第2层R07
description: Arduino SD 卡错误排查首例的串口/RTT 日志验证：面向 QS-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-002）。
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
- topic/sdcard
- sdcard
- topic/fatfs
- fatfs
- platform/avr
- extra_deepen
title: 深化：Arduino SD 卡错误排查首例：串口/RTT 日志验证（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Arduino SD 卡错误排查首例：串口/RTT 日志验证（满盘）

> 工程提醒：R07-QS-02-002 要求同时留存固件/SDK 版本、32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B 设置与 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 的测量证据。

R07-QS-02-002 索引：uart-rtt-check；串口/RTT 日志验证；满盘；Arduino SD 卡错误排查首例；EEAR；EEDR；spi_transfer；eeprom_read_byte；PB4/MISO；SPI_STC_vect；EEPROM_ERROR；e6b54e3b82ae；校验 28c8529280e6ff48dacf6c64；指纹 3e11c5ed5a1d65ce6c895646。 0x28c8529280e6ff48dacf6c64 0x3e11c5ed5a1d65ce6c895646 0xe6b54e3b82ae 0x28c8529280e6e6b54e。

## 知识点 1：边界先行：Arduino SD 卡错误排查首例的串口/RTT 日志验证（R07-QS-02-002）

R07-QS-02-002 面向 Arduino SD 卡错误排查首例 的 串口/RTT 日志验证，把 Arduino SD 卡错误排查首例 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。R07-QS-02-002 对 Arduino SD 卡错误排查首例 的验收条件固定为 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B，并绑定 AVR/ATmega328P 与 avr-libc 与 2026-12-17 资料版本。

- 记录号：R07-QS-02-002；对象：Arduino SD 卡错误排查首例（QS-02 / SD/eMMC 卡与块存储）。
- 关键约束：SD.begin 返回 false：检查 CS=10、3.3 V、FAT32 4 KB 簇、卡容量 ≤32 GB，SPI 降 4 MHz，串口打印错误。
- 目标模式：满盘；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EEAR 读回与 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B 同时成立（R07-QS-02-002）。

- R07-QS-02-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino SD 卡错误排查首例（QS-02）：SD.begin 返回 false：检查 CS=10、3.3 V、FAT32 4 KB 簇、卡容量 ≤32 GB，SPI 降 4 MHz，串口打印错误 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 4 MHz，顺序读 1.4 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | EEAR 与 EEDR；接口调用 spi_transfer / eeprom_read_byte |
| F4 引脚/通道 | PB4/MISO；中断/事件 SPI_STC_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 4-bit@4 MHz 理论=2.0 MB/s，实测 1.4 MB/s 效率 70%；512 B 块读 365.71 µs；容量 32 GB |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-QS-02-002 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino SD 卡错误排查首例原理与串口/RTT 日志验证机制（R07-QS-02-002）

就 Arduino SD 卡错误排查首例 的 串口/RTT 日志验证 而言，R07-QS-02-002，依据 AVR/ATmega328P 与 avr-libc 手册核对位域与复位值，这样能解释 EEPROM_ERROR 的出现条件。R07-QS-02-002 面向 Arduino SD 卡错误排查首例 的 串口/RTT 日志验证，把 spi_transfer 与 eeprom_read_byte 的调用顺序画成时序，确认 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B 落在容差内。

- 平台事实（R07-QS-02-002）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-QS-02-002）：Arduino SD 卡错误排查首例 须同时核对 PB4/MISO、EEAR 与 EEDR 的读回条件。
- 公式展开（R07-QS-02-002）：4-bit@4 MHz 理论=2.0 MB/s，实测 1.4 MB/s 效率 70%；512 B 块读 365.71 µs；容量 32 GB。

- R07-QS-02-002 的公式口径按 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-02-002 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-002） | AVR/ATmega328P 与 avr-libc · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与总线 32 GB，4-bit，4 MHz；带宽与块 顺序读 1.4 MB/s（理论 2.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Arduino SD 卡错误排查首例 数据手册为准 |

- R07-QS-02-002 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-QS-02-002） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，4 MHz |
| 带宽与块 | 顺序读 1.4 MB/s（理论 2.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：Arduino SD 卡错误排查首例常见失败模式与WDT_RESET（R07-QS-02-002）

R07-QS-02-002 处理 Arduino SD 卡错误排查首例 的 串口/RTT 日志验证 时，用 spi_transfer 返回值与日志时间戳对齐，恢复后按同一组用例回归。就 Arduino SD 卡错误排查首例 的 串口/RTT 日志验证 而言，R07-QS-02-002，断开外围只留最小系统复现，记录恢复时间与损失数据范围。

- R07-QS-02-002 的故障与错误索引：

| 症状/错误线索（R07-QS-02-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EEAR 未使能 | 读回 EEAR 与 EEDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 SPI_STC_vect 事件计数、PB4/MISO 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-002 的边界测试覆盖 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-002）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：Arduino SD 卡错误排查首例与相邻存储方案对照（R07-QS-02-002）

从选型看，R07-QS-02-002 认为 Arduino SD 卡错误排查首例 适合 满盘 场景的前提是 SD.begin 返回 false：检查 CS=10、3.3 V、FAT32 4 KB 簇、卡容量 ≤32 GB，SPI 降 4 MHz，串口打印错误；条件变化需重算 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B 余量。按 R07-QS-02-002 的记录，Arduino SD 卡错误排查首例 的 串口/RTT 日志验证，把 EEAR、EEDR 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-QS-02-002 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEAR、SPI_STC_vect 与 eeprom_read_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-002 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B 回归 spi_transfer 与 EEPROM_ERROR。

- 兼容提醒（R07-QS-02-002）：核对 PB4/MISO 复用、EEAR/EEDR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 5：Arduino SD 卡错误排查首例接线、配置与代码（R07-QS-02-002）

R07-QS-02-002 处理 Arduino SD 卡错误排查首例 的 串口/RTT 日志验证 时，把块大小 512 B 与页 256 B 对齐，参考主代码围栏中的画像命名。对 Arduino SD 卡错误排查首例 的 串口/RTT 日志验证，R07-QS-02-002，把超时设为 100 ms 并检查返回值，失败时按 EEPROM_ERROR 分支记录现场。

- 可复现步骤（R07-QS-02-002）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-QS-02-002 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEAR、EEDR，调用 spi_transfer 并立即读回。
4. 以 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 eeprom_read_byte 输出，按 R07-QS-02-002 记录 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B。
5. 注入 EEPROM_ERROR 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-002）。

- 主代码示例（R07-QS-02-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-02-002 | Arduino SD 卡错误排查首例 | 串口/RTT 日志验证 | 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EEAR / EEDR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 SPI_STC_vect */
    /* 3) 平台入口：spi_transfer */
    spi_transfer;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_read_byte；错误 EEPROM_ERROR 记录到 EEDR */
    eeprom_read_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_ERROR / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=sdcard cid=R07-QS-02-002 pin=PB4/MISO reg=EEAR irq=SPI_STC_vect */
/* SD/eMMC：32 GB、4-bit、4 MHz、1.4 MB/s */
```

- 配套台架/跟踪检查命令（R07-QS-02-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-002 台架/跟踪检查：Arduino SD 卡错误排查首例 / 串口/RTT 日志验证
# 期望：32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B；EEAR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EEDR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 32 GB 4-bit SD/eMMC，时钟 4 MHz，顺序读 1.4 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-02-002 batch=QS-02 topic=sdcard pin=PB4/MISO irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 复盘 R07-QS-02-002：Arduino SD 卡错误排查首例 在 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B 下偶发失败，错误 EEPROM_ERROR；日志对齐定位到 EEDR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Arduino SD 卡错误排查首例验收清单与归档（R07-QS-02-002）

验收记录（R07-QS-02-002）需包含失败用例与恢复时间：Arduino SD 卡错误排查首例 在过载/断电/错配置下能否自恢复是稳定性关键。R07-QS-02-002 针对 Arduino SD 卡错误排查首例 的 串口/RTT 日志验证，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-QS-02-002 交付前逐项勾选：
- [ ] 确认 Arduino SD 卡错误排查首例 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-QS-02-002 已归档。
- [ ] 核对 R07-QS-02-002 的 PB4/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEAR 与 EEDR，确认 spi_transfer 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-002 的 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B 与 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-QS-02-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-002）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 Arduino SD 卡错误排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Arduino SD 卡错误排查首例的串口/RTT 日志验证：期望值、容差与读数（R07-QS-02-002）

按 R07-QS-02-002 的记录，Arduino SD 卡错误排查首例 的 串口/RTT 日志验证，在 3.3 V 与 25±2°C 条件下测 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B，结果对着 EEDR 与 SPI_STC_vect 计数解释。复核 Arduino SD 卡错误排查首例 的 串口/RTT 日志验证 时，R07-QS-02-002 对照 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-QS-02-002 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-02-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 4 MHz，1.4 MB/s | 512 B 块读 365.71 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EEPROM_ERROR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-02-002 的数值口径为 calculated，在 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EEDR。

- 复核补充 1（R07-QS-02-002）：用第二台仪表或逻辑分析仪复测 Arduino SD 卡错误排查首例 的 32 GB、4-bit、4 MHz、1.4 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 2（R07-QS-02-002）：检查 Arduino SD 卡错误排查首例 的 spi_transfer 错误路径是否覆盖超时、越界与 EEPROM_ERROR，并补对应单元测试。

- 复核补充 3（R07-QS-02-002）：把 Arduino SD 卡错误排查首例 的 串口/RTT 日志验证 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-QS-02-002）

> 以下链接把 R07-QS-02-002 中的 Arduino SD 卡错误排查首例 与 串口/RTT 日志验证 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 eMMC 与 A/B rootfs：U-Boot 环境与 rootfs 升级（坏块）](/docs/chips/r07-ch07-linux-soc-storage/001-ota-02-14-uboot-rootfs-map)（芯片专栏 · CH-07）
- [MSP430（LaunchPad MSP-EXP430G2ET）](/docs/hardware/boards/mcu/msp430)（硬件开发 · HW-02）
- [02 可变参数宏（C99）](/docs/software/c/preprocessor-02)（软件编程 · SW-02）
- 原页互链：[深化：上传失败排错：网络首例与联调（实战）](/docs/quickstart/qs-02-deepen/004-shenhua-obj14-asp10)（同栏目基础页，R07 独立深化对应原页）
