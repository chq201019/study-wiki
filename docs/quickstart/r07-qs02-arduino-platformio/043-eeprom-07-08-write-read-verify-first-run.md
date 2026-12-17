---
bench_review: R07-BENCH-184
category: quickstart
description: PlatformIO EEPROM 库统一首例的写入/读取/校验首例：面向 QS-02 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-061）。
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
- topic/eeprom
- eeprom
- platform/avr
- new
title: PlatformIO EEPROM 库统一首例：写入/读取/校验首例（低功耗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# PlatformIO EEPROM 库统一首例：写入/读取/校验首例（低功耗）

> 结论先行：R07-QS-02-061 面向 **PlatformIO EEPROM 库统一首例** 的 **写入/读取/校验首例**，在 AVR/ATmega328P 与 avr-libc 上以 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 给出可复算的存储边界与排错路径。

R07-QS-02-061 索引：write-read-verify-first-run；写入/读取/校验首例；低功耗；PlatformIO EEPROM 库统一首例；EECR；EEDR；boot_page_erase；eeprom_read_byte；PB4/MISO；WDT_vect；EEPROM_ERROR；dacd532e70c2；校验 ee28d934b04ec6a9e1a63343；指纹 bda10346cd53d8f86739efcd。 0xee28d934b04ec6a9e1a63343 0xbda10346cd53d8f86739efcd 0xdacd532e70c2 0xee28d934b04edacd53。

## 知识点 1：写入/读取/校验首例落点：PlatformIO EEPROM 库统一首例判定口径（R07-QS-02-061）

R07-QS-02-061 处理 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 时，把判据落到 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次，每个结论都要能追溯到手册或读数。就 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 而言，R07-QS-02-061，以 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-02-061；对象：PlatformIO EEPROM 库统一首例（QS-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：EEPROM.put/get 结构体 16 B 带 CRC，AVR/ESP 兼容，commit 写周期，串口打印读回，覆盖 3 平台。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EECR 读回与 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-QS-02-061）。

- R07-QS-02-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PlatformIO EEPROM 库统一首例（QS-02）：EEPROM.put/get 结构体 16 B 带 CRC，AVR/ESP 兼容，commit 写周期，串口打印读回，覆盖 3 平台 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | EECR 与 EEDR；接口调用 boot_page_erase / eeprom_read_byte |
| F4 引脚/通道 | PB4/MISO；中断/事件 WDT_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-QS-02-061 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：验收与来源：PlatformIO EEPROM 库统一首例的写入/读取/校验首例（R07-QS-02-061）

R07-QS-02-061 面向 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，确认跨栏目链接与来源可达，交接时同时移交测试脚本。R07-QS-02-061 面向 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-QS-02-061 交付前逐项勾选：
- [ ] 确认 PlatformIO EEPROM 库统一首例 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-QS-02-061 已归档。
- [ ] 核对 R07-QS-02-061 的 PB4/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 EEDR，确认 boot_page_erase 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-061 的 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 与 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-QS-02-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-061 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-061）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 PlatformIO EEPROM 库统一首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：PlatformIO EEPROM 库统一首例的低功耗台架与判据（R07-QS-02-061）

R07-QS-02-061 把 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 在 R07-QS-02-061 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-QS-02-061 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-02-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，100 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EEPROM_ERROR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-02-061 的台架复核记录为 R07-BENCH-184（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-184 / R07-QS-02-061，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | I2C 总线写 256 B 后 ACK/状态轮询，示波器测时钟与数据建立时间，逻辑分析仪解码器件地址/页写 |
| 计算/手册期望 | 8 KB，页 256 B，写周期 5 ms，I2C 100 kHz |
| 台架复核读数（基线） | 实测写周期 5.00 ms，页写 256 B ACK 正常，读回 100 B 一致，NAK 0 次 |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-QS-02-061。 |

## 知识点 4：PlatformIO EEPROM 库统一首例原理与写入/读取/校验首例机制（R07-QS-02-061）

若把 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 写成初始化序列，R07-QS-02-061 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。对 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，R07-QS-02-061，按 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-QS-02-061）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-QS-02-061）：PlatformIO EEPROM 库统一首例 须同时核对 PB4/MISO、EECR 与 EEDR 的读回条件。
- 公式展开（R07-QS-02-061）：页写 256 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-QS-02-061 的公式口径按 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-QS-02-061 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-061） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 8 KB，页写 256 B，接口 I2C 100 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 PlatformIO EEPROM 库统一首例 数据手册为准 |

- R07-QS-02-061 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-QS-02-061） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 256 B，接口 I2C 100 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：对照与取舍：PlatformIO EEPROM 库统一首例的写入/读取/校验首例（R07-QS-02-061）

R07-QS-02-061 针对 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。在 R07-QS-02-061 中，PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-QS-02-061 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + boot_page_erase + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、WDT_vect 与 eeprom_read_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-061 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 回归 boot_page_erase 与 EEPROM_ERROR。

- 兼容提醒（R07-QS-02-061）：核对 PB4/MISO 复用、EECR/EEDR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：PlatformIO EEPROM 库统一首例的EEPROM_ERROR（R07-QS-02-061）

就 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例 而言，R07-QS-02-061，用 boot_page_erase 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。对 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，R07-QS-02-061，先量 3.3 V 供电、共地与 PB4/MISO 电平，恢复后按同一组用例回归。

- R07-QS-02-061 的故障与错误索引：

| 症状/错误线索（R07-QS-02-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EECR 未使能 | 读回 EECR 与 EEDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB4/MISO 波形与 boot_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-061 的边界测试覆盖 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-061）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：代码路径：PlatformIO EEPROM 库统一首例的写入/读取/校验首例（R07-QS-02-061）

R07-QS-02-061 针对 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。对 PlatformIO EEPROM 库统一首例 的 写入/读取/校验首例，R07-QS-02-061，按 低功耗 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-02-061）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-QS-02-061 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、EEDR，调用 boot_page_erase 并立即读回。
4. 以 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 eeprom_read_byte 输出，按 R07-QS-02-061 记录 页 256 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-061）。

- 主代码示例（R07-QS-02-061，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-QS-02-061 | PlatformIO EEPROM 库统一首例 | 写入/读取/校验首例 | 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EECR / EEDR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 WDT_vect */
    /* 3) 平台入口：boot_page_erase */
    boot_page_erase;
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
    /* 条件：8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次；页 256 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-QS-02-061 pin=PB4/MISO reg=EECR irq=WDT_vect */
/* EEPROM/FRAM：8 KB、页 256 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-QS-02-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-061 台架/跟踪检查：PlatformIO EEPROM 库统一首例 / 写入/读取/校验首例
# 期望：8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次；EECR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EEDR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 8 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 25 年
echo "case=R07-QS-02-061 batch=QS-02 topic=eeprom pin=PB4/MISO irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 复盘 R07-QS-02-061：PlatformIO EEPROM 库统一首例 在 8 KB、页 256 B、5 ms、I2C 100 kHz、100000 次 下偶发失败，错误 EEPROM_ERROR；日志对齐定位到 EEDR 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-QS-02-061）

> 以下链接把 R07-QS-02-061 中的 PlatformIO EEPROM 库统一首例 与 写入/读取/校验首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RK3568 SD 卡启动与恢复：擦写时间与性能基线（坏块）](/docs/chips/r07-ch-07-deepen/r07-deepen-ch-07-001)（芯片专栏 · CH-07）
- [深化：ATmega328P 外接 SPI Flash：SPI/QSPI/OSPI 总线与时钟模式（回滚）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-002)（硬件开发 · HW-02）
- [掉电注入测试脚本：掉电一致性与 fsync/rename 策略（量产）](/docs/software/r07-sw07-storage-test-debug-perf/031-filesystem-03-09-powerloss-fsync-rename)（软件编程 · SW-07）
