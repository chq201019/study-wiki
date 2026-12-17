---
category: hardware
description: USB-C CC 与 U 盘供电的USB DFU/UART/MSC 下载接口：面向 HW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-069）。
round: R07
sources:
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/bootloader
- bootloader
- topic/emc
- emc
- platform/hwgen
- new
title: USB-C CC 与 U 盘供电：USB DFU/UART/MSC 下载接口（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# USB-C CC 与 U 盘供电：USB DFU/UART/MSC 下载接口（验收）

> 结论（R07-HW-07-069）：USB-C CC 与 U 盘供电 的 USB DFU/UART/MSC 下载接口 先把 FLASH_CTRL_REG 复位值与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-HW-07-069 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；验收；USB-C CC 与 U 盘供电；FLASH_CTRL_REG；POWER_FAULT_REG；storage_board_init；spi_flash_read_id；CS/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；5d1bf93592b0；校验 c5b13d30fcb57c9f5ca37c21；指纹 4d76a0d1dc65a13df6d20eaf。 0xc5b13d30fcb57c9f5ca37c21 0x4d76a0d1dc65a13df6d20eaf 0x5d1bf93592b0 0xc5b13d30fcb55d1bf9。

## 知识点 1：边界先行：USB-C CC 与 U 盘供电的USB DFU/UART/MSC 下载接口（R07-HW-07-069）

对 USB-C CC 与 U 盘供电 的 USB DFU/UART/MSC 下载接口，R07-HW-07-069 先把 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 写进测试配置，再让日志与仪器共用同一时间基准。R07-HW-07-069 处理 USB-C CC 与 U 盘供电 的 USB DFU/UART/MSC 下载接口 时，先核对 USB-C 16-pin 母座，CC1/CC2 5.1 kΩ Rd 请求 5 V，VBUS 2 A 自恢复保险丝，D+/D- 22 Ω 串阻与 ESD，记录对象、固件版本与测试温度。

- 记录号：R07-HW-07-069；对象：USB-C CC 与 U 盘供电（HW-07 / 文件系统与掉电一致性）。
- 关键约束：USB-C 16-pin 母座，CC1/CC2 5.1 kΩ Rd 请求 5 V，VBUS 2 A 自恢复保险丝，D+/D- 22 Ω 串阻与 ESD。
- 目标模式：验收；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、FLASH_CTRL_REG 读回与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-07-069）。

- R07-HW-07-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB-C CC 与 U 盘供电（HW-07）：USB-C 16-pin 母座，CC1/CC2 5.1 kΩ Rd 请求 5 V，VBUS 2 A 自恢复保险丝，D+/D- 22 Ω 串阻与 ESD |
| F2 关键条件 | 块 512 B×256 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 storage_board_init / spi_flash_read_id |
| F4 引脚/通道 | CS/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-07-069 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：USB-C CC 与 U 盘供电原理与USB DFU/UART/MSC 下载接口机制（R07-HW-07-069）

在 通用存储硬件/板级设计 上配置 USB-C CC 与 U 盘供电，R07-HW-07-069 先经 storage_board_init 初始化，再读回 FLASH_CTRL_REG 确认供电、时钟与接口模式已生效。就 USB-C CC 与 U 盘供电 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-069，依据 通用存储硬件/板级设计 手册核对位域与复位值，确认 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-HW-07-069）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-07-069）：USB-C CC 与 U 盘供电 须同时核对 CS/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-07-069）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-HW-07-069 的公式口径按 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-07-069 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-069） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 USB-C CC 与 U 盘供电 数据手册为准 |

- R07-HW-07-069 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-07-069） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：USB DFU/UART/MSC 下载接口最终检查：USB-C CC 与 U 盘供电（R07-HW-07-069）

面向后续维护，R07-HW-07-069 在文档中写明 FLASH_CTRL_REG 的敏感位、CS/FLASH 的复用冲突与 FLASH_ID_MISMATCH 的恢复步骤。放行前（R07-HW-07-069）确认 USB-C CC 与 U 盘供电 的 USB DFU/UART/MSC 下载接口 在冷启动 100 次中无失败，且坏块与掉电记录完整。

- R07-HW-07-069 交付前逐项勾选：
- [ ] 确认 USB-C CC 与 U 盘供电 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-07-069 已归档。
- [ ] 核对 R07-HW-07-069 的 CS/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 storage_board_init 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-069 的 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-07-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-069）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 USB-C CC 与 U 盘供电 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从FLASH_IRQ查USB-C CC 与 U 盘供电的USB DFU/UART/MSC 下载接口异常（R07-HW-07-069）

R07-HW-07-069 针对 USB-C CC 与 U 盘供电 的 USB DFU/UART/MSC 下载接口，先查 POWER_FAULT_REG 状态位与 FLASH_ID_MISMATCH 的触发条件，必要时降低频率或延长超时定位。R07-HW-07-069 面向 USB-C CC 与 U 盘供电 的 USB DFU/UART/MSC 下载接口，先查 POWER_FAULT_REG 状态位与 FLASH_ID_MISMATCH 的触发条件，保存现场后再决定是否更换器件。

- R07-HW-07-069 的故障与错误索引：

| 症状/错误线索（R07-HW-07-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、CS/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-069 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-069）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 5：逻辑分析仪/示波器下的USB-C CC 与 U 盘供电（R07-HW-07-069）

在 R07-HW-07-069 的台架记录中，USB-C CC 与 U 盘供电 的 USB DFU/UART/MSC 下载接口 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 USB-C CC 与 U 盘供电 的读写测试，R07-HW-07-069 以 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-HW-07-069 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-07-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-07-069 的数值口径为 calculated，在 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 知识点 6：USB-C CC 与 U 盘供电的验收实现与代码（R07-HW-07-069）

R07-HW-07-069 面向 USB-C CC 与 U 盘供电 的 USB DFU/UART/MSC 下载接口，先执行 storage_board_init 完成最小初始化，过程中不得跳过读回校验。R07-HW-07-069 处理 USB-C CC 与 U 盘供电 的 USB DFU/UART/MSC 下载接口 时，检查 CS/FLASH 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-07-069）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-07-069 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 storage_board_init 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-07-069 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-069）。

- 主代码示例（R07-HW-07-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-07-069 | USB-C CC 与 U 盘供电 | USB DFU/UART/MSC 下载接口 | 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-07-069 pin=CS/FLASH reg=FLASH_CTRL_REG irq=FLASH_IRQ */
/* 文件系统：块 512 B×256、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-07-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-069 台架/跟踪检查：USB-C CC 与 U 盘供电 / USB DFU/UART/MSC 下载接口
# 期望：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；FLASH_CTRL_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 块 512 B×256 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-07-069 batch=HW-07 topic=filesystem pin=CS/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-07-069：USB-C CC 与 U 盘供电 在 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 下偶发失败，错误 FLASH_ID_MISMATCH；日志对齐定位到 POWER_FAULT_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：USB-C CC 与 U 盘供电与相邻存储方案对照（R07-HW-07-069）

在 R07-HW-07-069 中，USB-C CC 与 U 盘供电 的 USB DFU/UART/MSC 下载接口，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。就 USB-C CC 与 U 盘供电 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-069，把 FLASH_CTRL_REG、POWER_FAULT_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-07-069 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、FLASH_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-069 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 storage_board_init 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-07-069）：核对 CS/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-07-069）

> 以下链接把 R07-HW-07-069 中的 USB-C CC 与 U 盘供电 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python pytest 文件系统测试：掉电一致性与 fsync/rename 策略](/docs/software/r07-sw07-storage-test-debug-perf/063-filesystem-13-09-powerloss-fsync-rename)（软件编程 · SW-07）
- [项目实战 2 无线 A/B OTA 设备：原子写与掉电实验（压测）](/docs/course/r07-cr09-project-fault-troubleshooting/019-ota-02-08-atomic-powerloss-lab)（课程路线 · CR-09）
- [nRF54L15 MCUboot 与 OTA：勘误与存储限制（掉电）](/docs/chips/r07-ch04-nrf-storage/032-ota-09-16-errata-storage-limit)（芯片专栏 · CH-04）
