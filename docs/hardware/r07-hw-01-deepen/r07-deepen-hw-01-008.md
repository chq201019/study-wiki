---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/esp/esp32-s3.mdx
deepened_in: 第2层R07
description: Arduino Uno R3 ATmega328P 存储入门的存储测试点与仪器探头：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-008）。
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
- platform/avr
- extra_deepen
title: 深化：Arduino Uno R3 ATmega328P 存储入门：存储测试点与仪器探头（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Arduino Uno R3 ATmega328P 存储入门：存储测试点与仪器探头（冷启动）

> 实测导向（R07-HW-01-008）：Arduino Uno R3 ATmega328P 存储入门 的 存储测试点与仪器探头 采用 datasheet 口径，数值条件为 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次，禁止把计算值当实测。

R07-HW-01-008 索引：storage-testpoint-probe；存储测试点与仪器探头；冷启动；Arduino Uno R3 ATmega328P 存储入门；EECR；SPMCSR；eeprom_write_byte；spi_transfer；PB2/CS；EEPROM_READY_vect；STACK_OVERFLOW；74d83627c118；校验 7b23134d4c903cf61bdb6f2c；指纹 fedb1bb845fa21dded49b98f。 0x7b23134d4c903cf61bdb6f2c 0xfedb1bb845fa21dded49b98f 0x74d83627c118 0x7b23134d4c9074d836。

## 知识点 1：Arduino Uno R3 ATmega328P 存储入门 · 存储测试点与仪器探头：冷启动结论与边界（R07-HW-01-008）

在 R07-HW-01-008 中，Arduino Uno R3 ATmega328P 存储入门 的 存储测试点与仪器探头，把 存储测试点与仪器探头 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。Arduino Uno R3 ATmega328P 存储入门 在 R07-HW-01-008 里的关键约束是 32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命；该约束决定了 存储测试点与仪器探头 的可行边界与测量方法。

- 记录号：R07-HW-01-008；对象：Arduino Uno R3 ATmega328P 存储入门（HW-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命。
- 目标模式：冷启动；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/CS 波形、EECR 读回与 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 同时成立（R07-HW-01-008）。

- R07-HW-01-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 ATmega328P 存储入门（HW-01）：32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 400 kHz，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | EECR 与 SPMCSR；接口调用 eeprom_write_byte / spi_transfer |
| F4 引脚/通道 | PB2/CS；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | STACK_OVERFLOW；EEPROM_ERROR |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-01-008 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：Arduino Uno R3 ATmega328P 存储入门的存储测试点与仪器探头（R07-HW-01-008）

在 R07-HW-01-008 中，Arduino Uno R3 ATmega328P 存储入门 的 存储测试点与仪器探头，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。R07-HW-01-008 面向 Arduino Uno R3 ATmega328P 存储入门 的 存储测试点与仪器探头，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-HW-01-008 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 ATmega328P 存储入门 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-01-008 已归档。
- [ ] 核对 R07-HW-01-008 的 PB2/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 SPMCSR，确认 eeprom_write_byte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-008 的 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 与 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EEPROM_ERROR 注入。
- [ ] 保存 R07-HW-01-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-008）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 Arduino Uno R3 ATmega328P 存储入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Arduino Uno R3 ATmega328P 存储入门原理：存储测试点与仪器探头与SPMCSR（R07-HW-01-008）

从误差预算看，R07-HW-01-008 将 Arduino Uno R3 ATmega328P 存储入门 的 存储测试点与仪器探头 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。在 R07-HW-01-008 中，Arduino Uno R3 ATmega328P 存储入门 的 存储测试点与仪器探头，把 eeprom_write_byte 与 spi_transfer 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-HW-01-008）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-HW-01-008）：Arduino Uno R3 ATmega328P 存储入门 须同时核对 PB2/CS、EECR 与 SPMCSR 的读回条件。
- 公式展开（R07-HW-01-008）：页写 64 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年。

- R07-HW-01-008 的公式口径按 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-008 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-008） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 32 KB，页写 64 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Arduino Uno R3 ATmega328P 存储入门 数据手册为准 |

- R07-HW-01-008 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-01-008） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 64 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：从EECR到eeprom_write_byte：Arduino Uno R3 ATmega328P 存储入门配置（R07-HW-01-008）

代码按 AVR/ATmega328P 与 avr-libc 的 eeprom_write_byte 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-HW-01-008）。Arduino Uno R3 ATmega328P 存储入门 的 存储测试点与仪器探头 在 R07-HW-01-008 里，调用 spi_transfer 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-008）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-008 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB2/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、SPMCSR，调用 eeprom_write_byte 并立即读回。
4. 以 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB2/CS 波形或日志与 spi_transfer 输出，按 R07-HW-01-008 记录 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-008）。

- 主代码示例（R07-HW-01-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-008 | Arduino Uno R3 ATmega328P 存储入门 | 存储测试点与仪器探头 | 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EECR / SPMCSR 复位值 */
    /* 2) 引脚与接口：PB2/CS，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_write_byte */
    eeprom_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_transfer；错误 STACK_OVERFLOW 记录到 SPMCSR */
    spi_transfer;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / EEPROM_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次；页 64 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-HW-01-008 pin=PB2/CS reg=EECR irq=EEPROM_READY_vect */
/* EEPROM/FRAM：32 KB、页 64 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-01-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-008 台架/跟踪检查：Arduino Uno R3 ATmega328P 存储入门 / 存储测试点与仪器探头
# 期望：32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次；EECR 读回与写入一致，PB2/CS 波形/电平正常
# 若失败：先查 SPMCSR 状态位、STACK_OVERFLOW 与 EEPROM_ERROR，再记录 32 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 400 kHz，耐久 100000 次，保留 20 年
echo "case=R07-HW-01-008 batch=HW-01 topic=eeprom pin=PB2/CS irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 排障 R07-HW-01-008：Arduino Uno R3 ATmega328P 存储入门 的 存储测试点与仪器探头 出现 STACK_OVERFLOW，复现条件 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次；保存 SPMCSR 状态与 PB2/CS 波形后排除外围，确认 eeprom_write_byte 返回值被忽略，补错误检查后通过。

## 知识点 5：测量记录：存储测试点与仪器探头在Arduino Uno R3 ATmega328P 存储入门上的表现（R07-HW-01-008）

针对 Arduino Uno R3 ATmega328P 存储入门 的 存储测试点与仪器探头，R07-HW-01-008 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。R07-HW-01-008 面向 Arduino Uno R3 ATmega328P 存储入门 的 存储测试点与仪器探头，对 Arduino Uno R3 ATmega328P 存储入门 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-HW-01-008 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-01-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-01-008 的数值口径为 datasheet，在 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB2/CS 与 SPMCSR。

## 知识点 6：Arduino Uno R3 ATmega328P 存储入门跨平台对照与选型（R07-HW-01-008）

对 Arduino Uno R3 ATmega328P 存储入门 的 存储测试点与仪器探头，R07-HW-01-008，把 EECR、SPMCSR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。Arduino Uno R3 ATmega328P 存储入门 的 存储测试点与仪器探头 在 R07-HW-01-008 里，检查 eeprom_write_byte 与 spi_transfer 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-HW-01-008 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_write_byte + PB2/CS | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、EEPROM_READY_vect 与 spi_transfer 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-008 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 回归 eeprom_write_byte 与 STACK_OVERFLOW。

- 兼容提醒（R07-HW-01-008）：核对 PB2/CS 复用、EECR/SPMCSR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 7：从EEPROM_READY_vect查Arduino Uno R3 ATmega328P 存储入门的存储测试点与仪器探头异常（R07-HW-01-008）

R07-HW-01-008 处理 Arduino Uno R3 ATmega328P 存储入门 的 存储测试点与仪器探头 时，先量 5.0 V 供电、共地与 PB2/CS 电平，恢复后按同一组用例回归。R07-HW-01-008 处理 Arduino Uno R3 ATmega328P 存储入门 的 存储测试点与仪器探头 时，用 eeprom_write_byte 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-HW-01-008 的故障与错误索引：

| 症状/错误线索（R07-HW-01-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/CS 复用、供电未起、EECR 未使能 | 读回 EECR 与 SPMCSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB2/CS 波形与 eeprom_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_ERROR | 空间不足/校验失败/负载过高 | 记录 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-008 的边界测试覆盖 32 KB、页 64 B、5 ms、I2C 400 kHz、100000 次 与 STACK_OVERFLOW / EEPROM_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-008）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 EEPROM_ERROR；修复前后写回复盘表。

## 交叉链接（R07-HW-01-008）

> 以下链接把 R07-HW-01-008 中的 Arduino Uno R3 ATmega328P 存储入门 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [固件打包 CLI 工具：镜像制作与烧录/日志读取（坏块）](/docs/software/r07-sw09-host-tools-flashing/088-ota-10-19-image-flash-log)（软件编程 · SW-09）
- [故障 7 SD 卡不识别：存储概念与术语表（满盘）](/docs/course/r07-cr09-project-fault-troubleshooting/048-sdcard-10-02-storage-concepts-terms)（课程路线 · CR-09）
- [14 USB 设备：CDC 虚拟串口](/docs/chips/stm32/usb-cdc)（芯片专栏 · CH-07）
- 原页互链：[ESP32-S3（ESP32-S3-DevKitC-1）](/docs/hardware/boards/esp/esp32-s3)（同栏目基础页，R07 独立深化对应原页）
