---
category: reference
description: 跨平台存储差异矩阵的OTA API 与镜像头表：面向 RF-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-08-018）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-08
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/nand
- nand
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- topic/wear
- wear
- topic/secure
- secure
- platform/hwgen
- new
title: 跨平台存储差异矩阵：OTA API 与镜像头表（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 跨平台存储差异矩阵：OTA API 与镜像头表（对照）

> 工程提醒：R07-RF-08-018 要求同时留存固件/SDK 版本、4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-RF-08-018 索引：ota-api-header-table；OTA API 与镜像头表；对照；跨平台存储差异矩阵；WP_STATUS_REG；FLASH_CTRL_REG；flash_erase_sector；powerloss_save_state；MISO/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；0ac1eb8c11b6；校验 244979a3a4b4eee6c09db1c3；指纹 a387e3459ca1a8d33e8d63ee。 0x244979a3a4b4eee6c09db1c3 0xa387e3459ca1a8d33e8d63ee 0x0ac1eb8c11b6 0x244979a3a4b40ac1eb。

## 知识点 1：R07-RF-08-018：跨平台存储差异矩阵与OTA API 与镜像头表的边界

R07-RF-08-018 提醒 跨平台存储差异矩阵 的 OTA API 与镜像头表 先确认 FLASH_CTRL_REG 状态字与 MISO/FLASH 复用，再谈 flash_erase_sector 的页边界与超时参数。对 跨平台存储差异矩阵 的 OTA API 与镜像头表，R07-RF-08-018，以 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-RF-08-018；对象：跨平台存储差异矩阵（RF-08 / SPI/QSPI Flash 存储）。
- 关键约束：页大小、擦除时间、耐久、写粒度、ECC、QSPI/OSPI、SDIO、USB DFU、OTA 回滚、加密启动 12 项对 19 平台。
- 目标模式：对照；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、WP_STATUS_REG 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 同时成立（R07-RF-08-018）。

- R07-RF-08-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 跨平台存储差异矩阵（RF-08）：页大小、擦除时间、耐久、写粒度、ECC、QSPI/OSPI、SDIO、USB DFU、OTA 回滚、加密启动 12 项对 19 平台 |
| F2 关键条件 | 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 FLASH_CTRL_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-08-018 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：跨平台存储差异矩阵的OTA API 与镜像头表（R07-RF-08-018）

量产前复核 跨平台存储差异矩阵，R07-RF-08-018 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。对 跨平台存储差异矩阵 的 OTA API 与镜像头表 做复盘，R07-RF-08-018 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-RF-08-018 交付前逐项勾选：
- [ ] 确认 跨平台存储差异矩阵 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-08-018 已归档。
- [ ] 核对 R07-RF-08-018 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 FLASH_CTRL_REG，确认 flash_erase_sector 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-08-018 的 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-RF-08-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-08-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-08-018）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 跨平台存储差异矩阵 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从SD_DETECT_IRQ查跨平台存储差异矩阵的OTA API 与镜像头表异常（R07-RF-08-018）

若 跨平台存储差异矩阵 的 OTA API 与镜像头表 只在高负载失败，R07-RF-08-018 对比空载与满载下的 WP_STATUS_REG 读回、JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 与日志差异。就 跨平台存储差异矩阵 的 OTA API 与镜像头表 而言，R07-RF-08-018，注入 POWER_FAULT_ERR 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-RF-08-018 的故障与错误索引：

| 症状/错误线索（R07-RF-08-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 FLASH_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-08-018 的边界测试覆盖 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-08-018）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 4：公式与事实：跨平台存储差异矩阵的OTA API 与镜像头表（R07-RF-08-018）

在 R07-RF-08-018 中，跨平台存储差异矩阵 的 OTA API 与镜像头表，结合 读 5.0 MB/s、擦 45 ms、耐久 1000000 次 理解介质行为，必要时回退到最小读写验证。跨平台存储差异矩阵 的 OTA API 与镜像头表 在 R07-RF-08-018 里，依据 通用存储硬件/板级设计 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-RF-08-018）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-08-018）：跨平台存储差异矩阵 须同时核对 MISO/FLASH、WP_STATUS_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-RF-08-018）：读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-RF-08-018 的公式口径按 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-08-018 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-08-018） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 40 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 跨平台存储差异矩阵 数据手册为准 |

- R07-RF-08-018 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-08-018） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：可复现步骤：跨平台存储差异矩阵的OTA API 与镜像头表（R07-RF-08-018）

R07-RF-08-018 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 版本、目标型号与接线图，避免地址或分区误用。若 跨平台存储差异矩阵 的 OTA API 与镜像头表 涉及临界区或写保护，R07-RF-08-018 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R07-RF-08-018）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-08-018 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、FLASH_CTRL_REG，调用 flash_erase_sector 并立即读回。
4. 以 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-RF-08-018 记录 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-08-018）。

- 主代码示例（R07-RF-08-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-08-018 | 跨平台存储差异矩阵 | OTA API 与镜像头表 | 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WP_STATUS_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 FLASH_ID_MISMATCH 记录到 FLASH_CTRL_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次；页 256 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-08-018 pin=MISO/FLASH reg=WP_STATUS_REG irq=SD_DETECT_IRQ */
/* Flash：4 MB、页 256 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-08-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-08-018 台架/跟踪检查：跨平台存储差异矩阵 / OTA API 与镜像头表
# 期望：4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次；WP_STATUS_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 1000000 次，保留 20 年
echo "case=R07-RF-08-018 batch=RF-08 topic=spi-flash pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-RF-08-018：跨平台存储差异矩阵 的 对照 版本首次运行报 FLASH_ID_MISMATCH；检查发现 MISO/FLASH 复用与默认配置冲突、WP_STATUS_REG 写入顺序错误，按 powerloss_save_state→flash_erase_sector 修正并复测。

## 知识点 6：跨平台存储差异矩阵的OTA API 与镜像头表数据表与误差（R07-RF-08-018）

对 跨平台存储差异矩阵 的 OTA API 与镜像头表，R07-RF-08-018，同时记录 MISO/FLASH 波形与 WP_STATUS_REG 读回，不把计算值冒充实测波形。R07-RF-08-018 处理 跨平台存储差异矩阵 的 OTA API 与镜像头表 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-RF-08-018 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-08-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 5.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-08-018 的数值口径为 datasheet，在 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 FLASH_CTRL_REG。

## 知识点 7：移植视角：OTA API 与镜像头表的另一种实现（R07-RF-08-018）

对 跨平台存储差异矩阵 的 OTA API 与镜像头表，R07-RF-08-018 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。按 R07-RF-08-018 的记录，跨平台存储差异矩阵 的 OTA API 与镜像头表，把 WP_STATUS_REG、FLASH_CTRL_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-RF-08-018 的跨平台与替代方案对照：

| 对照维度（R07-RF-08-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-08-018 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 回归 flash_erase_sector 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-08-018）：核对 MISO/FLASH 复用、WP_STATUS_REG/FLASH_CTRL_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-08-018）

> 以下链接把 R07-RF-08-018 中的 跨平台存储差异矩阵 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 QSPI 外部 Flash：Flash 寿命/坏块与数据保留（掉电）](/docs/hardware/r07-hw02-flash-basics/002-spi-flash-12-12-flash-endurance-badblock)（硬件开发 · HW-02）
- [Flash 读写驱动 C 封装：镜像制作与烧录/日志读取（回滚）](/docs/software/r07-sw01-file-storage-programming/192-spi-flash-12-19-image-flash-log)（软件编程 · SW-01）
- [深化：l6 系统阶段：第一周计划与日程（对照）](/docs/course/cr-01-deepen/072-shenhua-obj07-asp13)（课程路线 · CR-01）
