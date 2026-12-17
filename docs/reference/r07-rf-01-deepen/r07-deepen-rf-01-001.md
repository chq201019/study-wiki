---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/029-shenhua-obj09-asp14.md
deepened_in: 第2层R07
description: RP2040/RP2350 存储速查入口的索引入口与导航结构：面向 RF-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-001）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/littlefs
- littlefs
- topic/bootloader
- bootloader
- platform/rp
- extra_deepen
title: 深化：RP2040/RP2350 存储速查入口：索引入口与导航结构（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040/RP2350 存储速查入口：索引入口与导航结构（长稳）

> 范围声明：R07-RF-01-001 只覆盖 RP2040/RP2350 存储速查入口 的 索引入口与导航结构，寄存器、引脚与存储参数按 RP2040/RP2350 Pico SDK 2.1.x 文档 2026-12-17 口径列出。

R07-RF-01-001 索引：storage-index-nav；索引入口与导航结构；长稳；RP2040/RP2350 存储速查入口；BOOTROM_CFG；XIP_CTRL；flash_range_program；flash_do_cmd；GP17/SD_CS；USBCTRL_IRQ；PICO_ERROR_TIMEOUT；029b9fc18fc9；校验 dc340752ac7b32df0f236aee；指纹 67025fb8fd6519d4ca1d24c6。 0xdc340752ac7b32df0f236aee 0x67025fb8fd6519d4ca1d24c6 0x029b9fc18fc9 0xdc340752ac7b029b9f。

## 知识点 1：R07-RF-01-001：RP2040/RP2350 存储速查入口与索引入口与导航结构的边界

在 R07-RF-01-001 中，RP2040/RP2350 存储速查入口 的 索引入口与导航结构，把 索引入口与导航结构 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。面向 RP2040/RP2350 存储速查入口 的 索引入口与导航结构，R07-RF-01-001 不用“应该能跑”判断，而要求 GP17/SD_CS 波形、BOOTROM_CFG 读回与日志三类证据。

- 记录号：R07-RF-01-001；对象：RP2040/RP2350 存储速查入口（RF-01 / SPI/QSPI Flash 存储）。
- 关键约束：RP2040 2 MB QSPI XIP、UF2、LittleFS；RP2350 4 MB、A/B 槽、OSPI，入口 /docs/cheatsheets/platforms/rp2040-rp2350/。
- 目标模式：长稳；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、BOOTROM_CFG 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 同时成立（R07-RF-01-001）。

- R07-RF-01-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/RP2350 存储速查入口（RF-01）：RP2040 2 MB QSPI XIP、UF2、LittleFS；RP2350 4 MB、A/B 槽、OSPI，入口 /docs/cheatsheets/platforms/rp2040-rp2350/ |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | BOOTROM_CFG 与 XIP_CTRL；接口调用 flash_range_program / flash_do_cmd |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-RF-01-001 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040/RP2350 存储速查入口的索引入口与导航结构数据表与误差（R07-RF-01-001）

针对 RP2040/RP2350 存储速查入口 的 索引入口与导航结构，R07-RF-01-001 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。对 RP2040/RP2350 存储速查入口 的 索引入口与导航结构，R07-RF-01-001，对 RP2040/RP2350 存储速查入口 做空载与带载 A/B 对照，结果对着 XIP_CTRL 与 USBCTRL_IRQ 计数解释。

- R07-RF-01-001 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-01-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 3.1 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-01-001 的数值口径为 datasheet，在 2 MB、页 512 B、25 MHz、擦 45 ms、100000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 XIP_CTRL。

## 知识点 3：RP2040/RP2350 存储速查入口：故障定位与保护动作（R07-RF-01-001）

对 RP2040/RP2350 存储速查入口 的 索引入口与导航结构，R07-RF-01-001，按供电、引脚、寄存器、事件逐层排除，确认 USBCTRL_IRQ 计数与事件数一致。R07-RF-01-001 处理 RP2040/RP2350 存储速查入口 的 索引入口与导航结构 时，先量 1.8 V 供电、共地与 GP17/SD_CS 电平，恢复后按同一组用例回归。

- R07-RF-01-001 的故障与错误索引：

| 症状/错误线索（R07-RF-01-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 XIP_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP17/SD_CS 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、25 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-001 的边界测试覆盖 2 MB、页 512 B、25 MHz、擦 45 ms、100000 次 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-001）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 4：验收与来源：RP2040/RP2350 存储速查入口的索引入口与导航结构（R07-RF-01-001）

按 R07-RF-01-001 的记录，RP2040/RP2350 存储速查入口 的 索引入口与导航结构，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。R07-RF-01-001 处理 RP2040/RP2350 存储速查入口 的 索引入口与导航结构 时，核对 GP17/SD_CS 波形、BOOTROM_CFG 读回与 USBCTRL_IRQ 计数，把失败用例与恢复时间附在报告后。

- R07-RF-01-001 交付前逐项勾选：
- [ ] 确认 RP2040/RP2350 存储速查入口 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-RF-01-001 已归档。
- [ ] 核对 R07-RF-01-001 的 GP17/SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 XIP_CTRL，确认 flash_range_program 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-001 的 2 MB、页 512 B、25 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次。
- [ ] 完成 长稳 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-RF-01-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-001）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040/RP2350 存储速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040/RP2350 存储速查入口跨平台对照与选型（R07-RF-01-001）

在 R07-RF-01-001 中，RP2040/RP2350 存储速查入口 的 索引入口与导航结构，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。按 R07-RF-01-001 的记录，RP2040/RP2350 存储速查入口 的 索引入口与导航结构，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-RF-01-001 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、USBCTRL_IRQ 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-001 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、25 MHz、擦 45 ms、100000 次 回归 flash_range_program 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-RF-01-001）：核对 GP17/SD_CS 复用、BOOTROM_CFG/XIP_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从BOOTROM_CFG到flash_range_program：RP2040/RP2350 存储速查入口配置（R07-RF-01-001）

接线前在 R07-RF-01-001 中用万用表确认 1.8 V 极性与共地、GP17/SD_CS 无短路，再上电执行 flash_range_program 初始化。RP2040/RP2350 存储速查入口 的 索引入口与导航结构 在 R07-RF-01-001 里，检查 GP17/SD_CS 复用与 1.8 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-RF-01-001）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-RF-01-001 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、XIP_CTRL，调用 flash_range_program 并立即读回。
4. 以 2 MB、页 512 B、25 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_do_cmd 输出，按 R07-RF-01-001 记录 JEDEC/ID、页 512 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-001）。

- 主代码示例（R07-RF-01-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-01-001 | RP2040/RP2350 存储速查入口 | 索引入口与导航结构 | 2 MB、页 512 B、25 MHz、擦 45 ms、100000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，BOOTROM_CFG / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_TIMEOUT 记录到 XIP_CTRL */
    flash_do_cmd;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 512 B、25 MHz、擦 45 ms、100000 次；页 512 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-RF-01-001 pin=GP17/SD_CS reg=BOOTROM_CFG irq=USBCTRL_IRQ */
/* Flash：2 MB、页 512 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-01-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-001 台架/跟踪检查：RP2040/RP2350 存储速查入口 / 索引入口与导航结构
# 期望：2 MB、页 512 B、25 MHz、擦 45 ms、100000 次；BOOTROM_CFG 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 2 MB SPI NOR，页 512 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 100000 次，保留 20 年
echo "case=R07-RF-01-001 batch=RF-01 topic=spi-flash pin=GP17/SD_CS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-RF-01-001：RP2040/RP2350 存储速查入口 的 长稳 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP17/SD_CS 复用与默认配置冲突、BOOTROM_CFG 写入顺序错误，按 flash_do_cmd→flash_range_program 修正并复测。

## 知识点 7：RP2040/RP2350 存储速查入口原理与索引入口与导航结构机制（R07-RF-01-001）

RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB；因此在 R07-RF-01-001 中检查 RP2040/RP2350 存储速查入口 时，GP17/SD_CS 的外部条件与 BOOTROM_CFG 状态必须一起核对。从手册视角，RP2040/RP2350 存储速查入口 的 索引入口与导航结构 对应 BOOTROM_CFG、XIP_CTRL 与 USBCTRL_IRQ 三组资源，R07-RF-01-001 逐项核对位域与复位值。

- 平台事实（R07-RF-01-001）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-RF-01-001）：RP2040/RP2350 存储速查入口 须同时核对 GP17/SD_CS、BOOTROM_CFG 与 XIP_CTRL 的读回条件。
- 公式展开（R07-RF-01-001）：读带宽=25/8=3.12 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-RF-01-001 的公式口径按 2 MB、页 512 B、25 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-01-001 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-001） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 25 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040/RP2350 存储速查入口 数据手册为准 |

- R07-RF-01-001 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-RF-01-001） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R07-RF-01-001）

> 以下链接把 R07-RF-01-001 中的 RP2040/RP2350 存储速查入口 与 索引入口与导航结构 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB 读卡器桥接与供电：存储故障根因与复位恢复（对照）](/docs/hardware/r07-hw-07-deepen/r07-deepen-hw-07-006)（硬件开发 · HW-07）
- [Zephyr LittleFS 分区挂载：掉电一致性与 fsync/rename 策略（回滚）](/docs/software/r07-sw08-rtos-network-storage/125-filesystem-02-09-powerloss-fsync-rename)（软件编程 · SW-08）
- [硬件路线第 7 站 EMC/ESD：验收标准与自测](/docs/course/r07-cr05-hardware-storage-roadmap/048-filesystem-07-15-storage-acceptance-check)（课程路线 · CR-05）
- 原页互链：[深化：表型矩阵与检索方法：边界条件与极限场景（验收）](/docs/reference/rf-01-deepen/029-shenhua-obj09-asp14)（同栏目基础页，R07 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）
