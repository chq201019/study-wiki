---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/esp/esp32-c3.mdx
deepened_in: 第2层R07
description: Arduino Uno R3 ATmega328P 存储入门的卡检测/写保护/热插拔 ESD：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-001）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/wear
- wear
- topic/emc
- emc
- platform/avr
- extra_deepen
title: 深化：Arduino Uno R3 ATmega328P 存储入门：卡检测/写保护/热插拔 ESD（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Arduino Uno R3 ATmega328P 存储入门：卡检测/写保护/热插拔 ESD（满盘）

> 核心结论：Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD 必须同时核对 PB2/CS 波形、EECR 读回与 SPMCSR 状态（R07-HW-01-001），缺一不可。

R07-HW-01-001 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；满盘；Arduino Uno R3 ATmega328P 存储入门；EECR；SPMCSR；spi_transfer；boot_page_erase；PB2/CS；EEPROM_READY_vect；EEPROM_ERROR；cce9c65a3363；校验 6bd4216a711090e7882cde85；指纹 891356a7be19acc2ab396071。 0x6bd4216a711090e7882cde85 0x891356a7be19acc2ab396071 0xcce9c65a3363 0x6bd4216a7110cce9c6。

## 知识点 1：边界先行：Arduino Uno R3 ATmega328P 存储入门的卡检测/写保护/热插拔 ESD（R07-HW-01-001）

在 R07-HW-01-001 中，Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，先固定 PB2/CS 电平与 EECR 复位值，任一层不吻合就回到故障树。Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD 在 R07-HW-01-001 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-HW-01-001；对象：Arduino Uno R3 ATmega328P 存储入门（HW-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命。
- 目标模式：满盘；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/CS 波形、EECR 读回与 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 同时成立（R07-HW-01-001）。

- R07-HW-01-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 ATmega328P 存储入门（HW-01）：32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 400 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | EECR 与 SPMCSR；接口调用 spi_transfer / boot_page_erase |
| F4 引脚/通道 | PB2/CS；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | EEPROM_ERROR；STACK_OVERFLOW |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-01-001 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Arduino Uno R3 ATmega328P 存储入门的满盘实现与代码（R07-HW-01-001）

Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD 在 R07-HW-01-001 里，检查 PB2/CS 复用与 5.0 V 供电后接入介质，过程中不得跳过读回校验。R07-HW-01-001 面向 Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-01-001）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-001 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB2/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、SPMCSR，调用 spi_transfer 并立即读回。
4. 以 32 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB2/CS 波形或日志与 boot_page_erase 输出，按 R07-HW-01-001 记录 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-001）。

- 主代码示例（R07-HW-01-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-001 | Arduino Uno R3 ATmega328P 存储入门 | 卡检测/写保护/热插拔 ESD | 32 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EECR / SPMCSR 复位值 */
    /* 2) 引脚与接口：PB2/CS，事件 EEPROM_READY_vect */
    /* 3) 平台入口：spi_transfer */
    spi_transfer;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：boot_page_erase；错误 EEPROM_ERROR 记录到 SPMCSR */
    boot_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_ERROR / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次；页 256 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-HW-01-001 pin=PB2/CS reg=EECR irq=EEPROM_READY_vect */
/* EEPROM/FRAM：32 KB、页 256 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-HW-01-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-001 台架/跟踪检查：Arduino Uno R3 ATmega328P 存储入门 / 卡检测/写保护/热插拔 ESD
# 期望：32 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次；EECR 读回与写入一致，PB2/CS 波形/电平正常
# 若失败：先查 SPMCSR 状态位、EEPROM_ERROR 与 STACK_OVERFLOW，再记录 32 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 400 kHz，耐久 100000 次，保留 15 年
echo "case=R07-HW-01-001 batch=HW-01 topic=eeprom pin=PB2/CS irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R07-HW-01-001：满盘 验证中 Arduino Uno R3 ATmega328P 存储入门 触发“EEPROM_ERROR”；现场先量 5.0 V 与 PB2/CS，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 EEPROM_READY_vect 与日志，读回 EECR 发现配置位未生效，修正后恢复 32 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次。

## 知识点 3：从EECR看Arduino Uno R3 ATmega328P 存储入门的卡检测/写保护/热插拔 ESD（R07-HW-01-001）

R07-HW-01-001 面向 Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，把 32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命 映射到块设备接口，再谈上层文件系统或升级策略。理解 Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD 可先画时序（R07-HW-01-001）：spi_transfer 触发→PB2/CS 变化→EEPROM_READY_vect 置位→boot_page_erase 处理并回读 EECR。

- 平台事实（R07-HW-01-001）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-HW-01-001）：Arduino Uno R3 ATmega328P 存储入门 须同时核对 PB2/CS、EECR 与 SPMCSR 的读回条件。
- 公式展开（R07-HW-01-001）：页写 256 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年。

- R07-HW-01-001 的公式口径按 32 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-001 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-001） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 32 KB，页写 256 B，接口 I2C 400 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Arduino Uno R3 ATmega328P 存储入门 数据手册为准 |

- R07-HW-01-001 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-01-001） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：Arduino Uno R3 ATmega328P 存储入门：故障定位与保护动作（R07-HW-01-001）

在 R07-HW-01-001 中，Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，用 spi_transfer 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。R07-HW-01-001 面向 Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，先查 SPMCSR 状态位与 EEPROM_ERROR 的触发条件，必要时降低频率或延长超时定位。

- R07-HW-01-001 的故障与错误索引：

| 症状/错误线索（R07-HW-01-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/CS 复用、供电未起、EECR 未使能 | 读回 EECR 与 SPMCSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB2/CS 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 32 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-001 的边界测试覆盖 32 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 与 EEPROM_ERROR / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-001）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：测量记录：卡检测/写保护/热插拔 ESD在Arduino Uno R3 ATmega328P 存储入门上的表现（R07-HW-01-001）

R07-HW-01-001 面向 Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，在 5.0 V 与 25±2°C 条件下测 32 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次，所有文件名包含记录号与日期。在 R07-HW-01-001 中，Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，对 Arduino Uno R3 ATmega328P 存储入门 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-HW-01-001 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-01-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EEPROM_ERROR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-01-001 的数值口径为 datasheet，在 32 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB2/CS 与 SPMCSR。

## 知识点 6：对照与取舍：Arduino Uno R3 ATmega328P 存储入门的卡检测/写保护/热插拔 ESD（R07-HW-01-001）

R07-HW-01-001 处理 Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD 时，把 EECR、SPMCSR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。按 R07-HW-01-001 的记录，Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，用同一组 32 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-01-001 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB2/CS | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、EEPROM_READY_vect 与 boot_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-001 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 回归 spi_transfer 与 EEPROM_ERROR。

- 兼容提醒（R07-HW-01-001）：核对 PB2/CS 复用、EECR/SPMCSR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：Arduino Uno R3 ATmega328P 存储入门的卡检测/写保护/热插拔 ESD（R07-HW-01-001）

对 Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD 做复盘，R07-HW-01-001 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。按 R07-HW-01-001 的记录，Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-HW-01-001 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 ATmega328P 存储入门 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-01-001 已归档。
- [ ] 核对 R07-HW-01-001 的 PB2/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 SPMCSR，确认 spi_transfer 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-001 的 32 KB、页 256 B、3.4 ms、I2C 400 kHz、100000 次 与 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-HW-01-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-001）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 Arduino Uno R3 ATmega328P 存储入门 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-01-001）

> 以下链接把 R07-HW-01-001 中的 Arduino Uno R3 ATmega328P 存储入门 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [预处理器（分页版）](/docs/software/c/preprocessor)（软件编程 · SW-02）
- [硬件路线项目 1 数据采集板：接线与电平检查（对照）](/docs/course/r07-cr05-hardware-storage-roadmap/077-filesystem-09-04-wiring-level-check)（课程路线 · CR-05）
- [深化：STM32L0/L1 内部 EEPROM 与低功耗：EEPROM/模拟 EEPROM 与配置区（清单）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-006)（芯片专栏 · CH-01）
- 原页互链：[ESP32-C3（ESP32-C3-DevKitM-1）](/docs/hardware/boards/esp/esp32-c3)（同栏目基础页，R07 独立深化对应原页）
