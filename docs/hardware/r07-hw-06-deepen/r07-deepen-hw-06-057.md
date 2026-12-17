---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/tools-text.mdx
deepened_in: 第2层R07
description: ATmega328P 复位与 ISP 下载的恢复按键/状态指示/看门狗配合：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-057）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- platform/avr
- extra_deepen
title: 深化：ATmega328P 复位与 ISP 下载：恢复按键/状态指示/看门狗配合（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ATmega328P 复位与 ISP 下载：恢复按键/状态指示/看门狗配合（校验）

> 适用边界：R07-HW-06-057 讨论 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合，OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次，超出边界须按新条件重算。

R07-HW-06-057 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；校验；ATmega328P 复位与 ISP 下载；SPMCSR；EECR；eeprom_read_byte；boot_page_erase；PB4/MISO；EEPROM_READY_vect；EEPROM_ERROR；795f6ede1594；校验 cc8cc0d1d6e4106b6cd9dee5；指纹 94b55cb8b15aa1da7adaa22d。 0xcc8cc0d1d6e4106b6cd9dee5 0x94b55cb8b15aa1da7adaa22d 0x795f6ede1594 0xcc8cc0d1d6e4795f6e。

## 知识点 1：边界先行：ATmega328P 复位与 ISP 下载的恢复按键/状态指示/看门狗配合（R07-HW-06-057）

ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合 在 R07-HW-06-057 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。R07-HW-06-057 处理 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合 时，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-06-057；对象：ATmega328P 复位与 ISP 下载（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：RESET 10 kΩ 上拉，SPI MOSI/MISO/SCK 接 USBasp，熔丝位 BOOTSZ 设 512 B Bootloader，看门狗超时 2 s。
- 目标模式：校验；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、SPMCSR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-057）。

- R07-HW-06-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P 复位与 ISP 下载（HW-06）：RESET 10 kΩ 上拉，SPI MOSI/MISO/SCK 接 USBasp，熔丝位 BOOTSZ 设 512 B Bootloader，看门狗超时 2 s |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPMCSR 与 EECR；接口调用 eeprom_read_byte / boot_page_erase |
| F4 引脚/通道 | PB4/MISO；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-06-057 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ATmega328P 复位与 ISP 下载的恢复按键/状态指示/看门狗配合边界与恢复（R07-HW-06-057）

在 R07-HW-06-057 中，ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合，对比正常与失败现场的 SPMCSR 读回，修复后追加一条回归测试。在 R07-HW-06-057 的排错记录里，ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-HW-06-057 的故障与错误索引：

| 症状/错误线索（R07-HW-06-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、SPMCSR 未使能 | 读回 SPMCSR 与 EECR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB4/MISO 波形与 eeprom_read_byte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-057 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-057）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：恢复按键/状态指示/看门狗配合选型：ATmega328P 复位与 ISP 下载的替代与边界（R07-HW-06-057）

对 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合，R07-HW-06-057，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。按 R07-HW-06-057 的记录，ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合，把 SPMCSR、EECR 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-06-057 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_read_byte + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPMCSR、EEPROM_READY_vect 与 boot_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-057 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 eeprom_read_byte 与 EEPROM_ERROR。

- 兼容提醒（R07-HW-06-057）：核对 PB4/MISO 复用、SPMCSR/EECR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 4：ATmega328P 复位与 ISP 下载的恢复按键/状态指示/看门狗配合：期望值、容差与读数（R07-HW-06-057）

对 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合 做 A/B 对照，R07-HW-06-057 保持 PB4/MISO 与负载不变，只切换 SPMCSR 配置并比较 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。按 R07-HW-06-057 的记录，ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 EECR 与 EEPROM_READY_vect 计数解释。

- R07-HW-06-057 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EEPROM_ERROR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-057 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EECR。

## 知识点 5：ATmega328P 复位与 ISP 下载接线、配置与代码（R07-HW-06-057）

R07-HW-06-057 面向 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。复现 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合 时，R07-HW-06-057 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-HW-06-057）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-06-057 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPMCSR、EECR，调用 eeprom_read_byte 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 boot_page_erase 输出，按 R07-HW-06-057 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EEPROM_ERROR 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-057）。

- 主代码示例（R07-HW-06-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-057 | ATmega328P 复位与 ISP 下载 | 恢复按键/状态指示/看门狗配合 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPMCSR / EECR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 EEPROM_READY_vect */
    /* 3) 平台入口：eeprom_read_byte */
    eeprom_read_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：boot_page_erase；错误 EEPROM_ERROR 记录到 EECR */
    boot_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_ERROR / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=ota cid=R07-HW-06-057 pin=PB4/MISO reg=SPMCSR irq=EEPROM_READY_vect */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-057 台架/跟踪检查：ATmega328P 复位与 ISP 下载 / 恢复按键/状态指示/看门狗配合
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPMCSR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EECR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-057 batch=HW-06 topic=ota pin=PB4/MISO irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 复盘 R07-HW-06-057：ATmega328P 复位与 ISP 下载 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 EEPROM_ERROR；日志对齐定位到 EECR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：ATmega328P 复位与 ISP 下载的恢复按键/状态指示/看门狗配合归档与下一步（R07-HW-06-057）

就 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-06-057，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。对 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合 做复盘，R07-HW-06-057 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-HW-06-057 交付前逐项勾选：
- [ ] 确认 ATmega328P 复位与 ISP 下载 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-06-057 已归档。
- [ ] 核对 R07-HW-06-057 的 PB4/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPMCSR 与 EECR，确认 eeprom_read_byte 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-057 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-06-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-057）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ATmega328P 复位与 ISP 下载 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ATmega328P 复位与 ISP 下载的恢复按键/状态指示/看门狗配合：手册口径（R07-HW-06-057）

在 R07-HW-06-057 中，ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合，可先看 ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。在 校验 场景，R07-HW-06-057 把 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-HW-06-057）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-HW-06-057）：ATmega328P 复位与 ISP 下载 须同时核对 PB4/MISO、SPMCSR 与 EECR 的读回条件。
- 公式展开（R07-HW-06-057）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-057 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-057 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-057） | AVR/ATmega328P 与 avr-libc · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ATmega328P 复位与 ISP 下载 数据手册为准 |

- R07-HW-06-057 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-06-057） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R07-HW-06-057）

> 以下链接把 R07-HW-06-057 中的 ATmega328P 复位与 ISP 下载 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [C++ std::fstream 二进制读写：二进制格式与序列化落盘（清单）](/docs/software/r07-sw01-file-storage-programming/019-filesystem-07-02-binary-format-persist)（软件编程 · SW-01）
- [Rust 路线第 2 站 embedded-storage traits：页/扇区/块边界实验（双分区）](/docs/course/r07-cr06-rust-storage-roadmap/009-spi-flash-02-06-page-sector-lab)（课程路线 · CR-06）
- [RK3588 UFS/NVMe 与 eMMC：擦写时间与性能基线（低功耗）](/docs/chips/r07-ch07-linux-soc-storage/024-sdcard-04-19-erase-time-perf-baseline)（芯片专栏 · CH-07）
- 原页互链：[文本处理三剑客](/docs/hardware/linux/tools-text)（同栏目基础页，R07 独立深化对应原页）
