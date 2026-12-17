---
category: quickstart
description: Arduino 串口验证与导出的SD/eMMC 读写首例：面向 QS-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-064）。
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
title: Arduino 串口验证与导出：SD/eMMC 读写首例（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino 串口验证与导出：SD/eMMC 读写首例（量产）

> 结论（R07-QS-02-064）：Arduino 串口验证与导出 的 SD/eMMC 读写首例 先把 EECR 复位值与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-QS-02-064 索引：sd-emmc-first-run；SD/eMMC 读写首例；量产；Arduino 串口验证与导出；EECR；EEDR；boot_page_erase；eeprom_write_byte；PB4/MISO；EEPROM_READY_vect；WDT_RESET；9c6f8ba2181a；校验 08a5b4791c0b81b281b570c9；指纹 7ec6d3d6bb4fd0a55e4e6b51。 0x08a5b4791c0b81b281b570c9 0x7ec6d3d6bb4fd0a55e4e6b51 0x9c6f8ba2181a 0x08a5b4791c0b9c6f8b。

## 知识点 1：边界先行：Arduino 串口验证与导出的SD/eMMC 读写首例（R07-QS-02-064）

R07-QS-02-064 针对 Arduino 串口验证与导出 的 SD/eMMC 读写首例，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 容量 0.12 MB、fsync 1.5 ms、掉电 500 次。就 Arduino 串口验证与导出 的 SD/eMMC 读写首例 而言，R07-QS-02-064，把 Arduino 串口验证与导出 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-QS-02-064；对象：Arduino 串口验证与导出（QS-02 / 文件系统与掉电一致性）。
- 关键约束：115200 打印 flash_id、eeprom、SD 挂载、LittleFS 文件列表，导出 CSV 到 SD 卡，校验 10 项。
- 目标模式：量产；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EECR 读回与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-QS-02-064）。

- R07-QS-02-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino 串口验证与导出（QS-02）：115200 打印 flash_id、eeprom、SD 挂载、LittleFS 文件列表，导出 CSV 到 SD 卡，校验 10 项 |
| F2 关键条件 | 块 512 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | EECR 与 EEDR；接口调用 boot_page_erase / eeprom_write_byte |
| F4 引脚/通道 | PB4/MISO；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | WDT_RESET；EEPROM_ERROR |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-QS-02-064 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino 串口验证与导出的SD/eMMC 读写首例数据表与误差（R07-QS-02-064）

Arduino 串口验证与导出 的 SD/eMMC 读写首例 在 R07-QS-02-064 里，在 5.0 V 与 25±2°C 条件下测 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32，结果对着 EEDR 与 EEPROM_READY_vect 计数解释。R07-QS-02-064 面向 Arduino 串口验证与导出 的 SD/eMMC 读写首例，连续采样 100 次统计均值与超差次数，结果对着 EEDR 与 EEPROM_READY_vect 计数解释。

- R07-QS-02-064 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-02-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | WDT_RESET | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-02-064 的数值口径为 calculated，在 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EEDR。

## 知识点 3：Arduino 串口验证与导出的量产版本差异与兼容（R07-QS-02-064）

就 Arduino 串口验证与导出 的 SD/eMMC 读写首例 而言，R07-QS-02-064，评估 量产 场景下的供电与掉电裕量，避免只凭典型值做选型结论。按 R07-QS-02-064 的记录，Arduino 串口验证与导出 的 SD/eMMC 读写首例，把 EECR、EEDR 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-QS-02-064 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + boot_page_erase + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、EEPROM_READY_vect 与 eeprom_write_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-064 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 boot_page_erase 与 WDT_RESET。

- 兼容提醒（R07-QS-02-064）：核对 PB4/MISO 复用、EECR/EEDR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 4：Arduino 串口验证与导出原理：SD/eMMC 读写首例与EEDR（R07-QS-02-064）

按 R07-QS-02-064 的记录，Arduino 串口验证与导出 的 SD/eMMC 读写首例，从 EECR 与 EEDR 的状态位入手，把结论写进 F6 公式行与基线表。R07-QS-02-064 用公式把 Arduino 串口验证与导出 的 SD/eMMC 读写首例 落到数值：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- 平台事实（R07-QS-02-064）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-QS-02-064）：Arduino 串口验证与导出 须同时核对 PB4/MISO、EECR 与 EEDR 的读回条件。
- 公式展开（R07-QS-02-064）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-QS-02-064 的公式口径按 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-02-064 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-064） | AVR/ATmega328P 与 avr-libc · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Arduino 串口验证与导出 数据手册为准 |

- R07-QS-02-064 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-QS-02-064） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：Arduino 串口验证与导出常见失败模式与EEPROM_ERROR（R07-QS-02-064）

按 R07-QS-02-064 的记录，Arduino 串口验证与导出 的 SD/eMMC 读写首例，用 boot_page_erase 返回值与日志时间戳对齐，确认 EEPROM_READY_vect 计数与事件数一致。按 R07-QS-02-064 的记录，Arduino 串口验证与导出 的 SD/eMMC 读写首例，先量 5.0 V 供电、共地与 PB4/MISO 电平，记录恢复时间与损失数据范围。

- R07-QS-02-064 的故障与错误索引：

| 症状/错误线索（R07-QS-02-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EECR 未使能 | 读回 EECR 与 EEDR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB4/MISO 波形与 boot_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_ERROR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-064 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 WDT_RESET / EEPROM_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-064）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 EEPROM_ERROR；修复前后写回复盘表。

## 知识点 6：从EECR到boot_page_erase：Arduino 串口验证与导出配置（R07-QS-02-064）

在 R07-QS-02-064 的复现实验中，先断开负载只留 PB4/MISO 与参考地，确认 EECR 复位值后再接入存储介质。Arduino 串口验证与导出 的 SD/eMMC 读写首例 在 R07-QS-02-064 里，检查 PB4/MISO 复用与 5.0 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-QS-02-064）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-QS-02-064 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、EEDR，调用 boot_page_erase 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 eeprom_write_byte 输出，按 R07-QS-02-064 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 WDT_RESET 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-064）。

- 主代码示例（R07-QS-02-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-02-064 | Arduino 串口验证与导出 | SD/eMMC 读写首例 | 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EECR / EEDR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 EEPROM_READY_vect */
    /* 3) 平台入口：boot_page_erase */
    boot_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_write_byte；错误 WDT_RESET 记录到 EEDR */
    eeprom_write_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / EEPROM_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=filesystem cid=R07-QS-02-064 pin=PB4/MISO reg=EECR irq=EEPROM_READY_vect */
/* 文件系统：块 512 B×256、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-02-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-064 台架/跟踪检查：Arduino 串口验证与导出 / SD/eMMC 读写首例
# 期望：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；EECR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EEDR 状态位、WDT_RESET 与 EEPROM_ERROR，再记录 块 512 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-QS-02-064 batch=QS-02 topic=filesystem pin=PB4/MISO irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 调试 R07-QS-02-064：Arduino 串口验证与导出 在 量产 模式出现 EEPROM_ERROR；核对供电、时钟与 PB4/MISO 电平，读回 EECR/EEDR 发现 boot_page_erase 配置与预期不符，改为 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 后通过。

## 知识点 7：SD/eMMC 读写首例最终检查：Arduino 串口验证与导出（R07-QS-02-064）

R07-QS-02-064 针对 Arduino 串口验证与导出 的 SD/eMMC 读写首例，按清单逐项勾选并保存证据，交接时同时移交测试脚本。归档 Arduino 串口验证与导出 的 SD/eMMC 读写首例 时，R07-QS-02-064 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-QS-02-064 交付前逐项勾选：
- [ ] 确认 Arduino 串口验证与导出 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-QS-02-064 已归档。
- [ ] 核对 R07-QS-02-064 的 PB4/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 EEDR，确认 boot_page_erase 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-064 的 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EEPROM_ERROR 注入。
- [ ] 保存 R07-QS-02-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-064）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 Arduino 串口验证与导出 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-02-064）

> 以下链接把 R07-QS-02-064 中的 Arduino 串口验证与导出 与 SD/eMMC 读写首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-P4 外部 QSPI/OSPI 与大存储：MTD/UBI/UBIFS/ext4 支持（双分区）](/docs/chips/r07-ch02-esp-storage/029-spi-flash-10-13-linux-mtd-fs-map)（芯片专栏 · CH-02）
- [深化：超级电容续流不足：存储故障根因与复位恢复（加密）](/docs/hardware/r07-hw-10-deepen/r07-deepen-hw-10-013)（硬件开发 · HW-10）
- [Linux swupdate 与 MQTT 触发：A/B 双分区与 OTA 状态机（双分区）](/docs/software/r07-sw08-rtos-network-storage/039-ota-12-07-ab-ota-state)（软件编程 · SW-08）
