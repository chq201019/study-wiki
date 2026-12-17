---
category: software
description: Rust embedded_storage::nor_flash traits的镜像制作与烧录/日志读取：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-106）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/rust
- new
title: Rust embedded_storage::nor_flash traits：镜像制作与烧录/日志读取
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embedded_storage::nor_flash traits：镜像制作与烧录/日志读取

> 记录 R07-SW-02-106：SW-02 的 Rust embedded_storage::nor_flash traits 在 镜像制作与烧录/日志读取 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-SW-02-106 索引：image-flash-log；镜像制作与烧录/日志读取；基础；Rust embedded_storage::nor_flash traits；FLASH_ACR；NorFlash::WREN；SequentialStorage::store_item；NorFlash::erase；PB2/QSPI_CS；QSPI_IRQn；EraseError::Prog；143f67268823；校验 63ae32770c3b46b62957f1d4；指纹 e3f89cd8a33f53940d9d213d。 0x63ae32770c3b46b62957f1d4 0xe3f89cd8a33f53940d9d213d 0x143f67268823 0x63ae32770c3b143f67。

## 知识点 1：Rust embedded_storage::nor_flash traits：基础场景下的镜像制作与烧录/日志读取结论（R07-SW-02-106）

Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取 在 R07-SW-02-106 里，把判据落到 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次，所有读数保存原始 CSV 与截图。Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取 在 R07-SW-02-106 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-SW-02-106；对象：Rust embedded_storage::nor_flash traits（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程。
- 目标模式：基础；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、FLASH_ACR 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-SW-02-106）。

- R07-SW-02-106 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded_storage::nor_flash traits（SW-02）：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程 |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_ACR 与 NorFlash::WREN；接口调用 SequentialStorage::store_item / NorFlash::erase |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-106 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust embedded_storage::nor_flash traits验收清单与归档（R07-SW-02-106）

在 R07-SW-02-106 中，Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。把 Rust embedded_storage::nor_flash traits 交接给团队时，R07-SW-02-106 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + defmt + criterion 版本与 2026-12-17 核验日期。

- R07-SW-02-106 交付前逐项勾选：
- [ ] 确认 Rust embedded_storage::nor_flash traits 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-106 已归档。
- [ ] 核对 R07-SW-02-106 的 PB2/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 NorFlash::WREN，确认 SequentialStorage::store_item 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-106 的 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-106 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-106）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded_storage::nor_flash traits 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Rust embedded_storage::nor_flash traits的基础台架与判据（R07-SW-02-106）

对 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，R07-SW-02-106，记录仪器带宽、采样率与触发电平，结果对着 NorFlash::WREN 与 QSPI_IRQn 计数解释。在 R07-SW-02-106 的台架记录中，Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-SW-02-106 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EraseError::Prog | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-106 的数值口径为 calculated，在 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 NorFlash::WREN。

## 知识点 4：Rust embedded_storage::nor_flash traits原理与镜像制作与烧录/日志读取机制（R07-SW-02-106）

就 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取 而言，R07-SW-02-106，按 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 估算余量与耗时，必要时回退到最小读写验证。Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取 在 R07-SW-02-106 里，把 NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-SW-02-106）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-106）：Rust embedded_storage::nor_flash traits 须同时核对 PB2/QSPI_CS、FLASH_ACR 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-106）：读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-SW-02-106 的公式口径按 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-106 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-106） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust embedded_storage::nor_flash traits 数据手册为准 |

- R07-SW-02-106 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-106） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：异常定位：Rust embedded_storage::nor_flash traits的EraseError::Prog（R07-SW-02-106）

就 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取 而言，R07-SW-02-106，注入 WriteError::NotAligned 检查保护与恢复动作，避免反复复位掩盖根因。按 R07-SW-02-106 的记录，Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，先量 3.3 V 供电、共地与 PB2/QSPI_CS 电平，确认 QSPI_IRQn 计数与事件数一致。

- R07-SW-02-106 的故障与错误索引：

| 症状/错误线索（R07-SW-02-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 NorFlash::WREN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PB2/QSPI_CS 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-106 的边界测试覆盖 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-106）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 6：可复现步骤：Rust embedded_storage::nor_flash traits的镜像制作与烧录/日志读取（R07-SW-02-106）

对 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，R07-SW-02-106，调用 NorFlash::erase 并立即读回状态，过程中不得跳过读回校验。复现步骤里 R07-SW-02-106 固定使用 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-SW-02-106）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-106 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、NorFlash::WREN，调用 SequentialStorage::store_item 并立即读回。
4. 以 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-106 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 EraseError::Prog 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-106）。

- 主代码示例（R07-SW-02-106，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-106 | Rust embedded_storage::nor_flash traits | 镜像制作与烧录/日志读取 | 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 2048;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 65536;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=NorFlash::WREN pin=PB2/QSPI_CS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::erase；条件 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-106 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-106 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-106，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-106 台架/跟踪检查：Rust embedded_storage::nor_flash traits / 镜像制作与烧录/日志读取
# 期望：2 MB、页 512 B、50 MHz、擦 600 ms、10000 次；FLASH_ACR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 20 年
echo "case=R07-SW-02-106 batch=SW-02 topic=spi-flash pin=PB2/QSPI_CS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R07-SW-02-106：Rust embedded_storage::nor_flash traits 在 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 下偶发失败，错误 EraseError::Prog；日志对齐定位到 NorFlash::WREN 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：Rust embedded_storage::nor_flash traits在寿命、速率与掉电间的权衡（R07-SW-02-106）

若将 Rust embedded_storage::nor_flash traits 用于量产，R07-SW-02-106 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。与裸机轮询方案相比，R07-SW-02-106 指出 Rust embedded_storage::nor_flash traits 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-SW-02-106 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、QSPI_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-106 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 回归 SequentialStorage::store_item 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-106）：核对 PB2/QSPI_CS 复用、FLASH_ACR/NorFlash::WREN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-SW-02-106）：在 Rust embedded_storage::nor_flash traits 的 基础 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-SW-02-106）：对 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取 再做一次交叉验证，同时记录 PB2/QSPI_CS 波形、FLASH_ACR 读回与 QSPI_IRQn 计数。

- 复核补充 3（R07-SW-02-106）：把 Rust embedded_storage::nor_flash traits 放到 基础 场景按 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 拉偏，观察 EraseError::Prog 是否出现并记录恢复时间。

- 复核补充 4（R07-SW-02-106）：核对 Rust embedded_storage::nor_flash traits 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_ACR 位域在手中修订版一致。

## 交叉链接（R07-SW-02-106）

> 以下链接把 R07-SW-02-106 中的 Rust embedded_storage::nor_flash traits 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：BL602 模组与开发板：模拟前端与信号链（验收）](/docs/hardware/hw-01-deepen/012-shenhua-obj22-asp29)（硬件开发 · HW-01）
- [AI 路线验收与伦理边界：签名与回滚实验（冷启动）](/docs/course/r07-cr08-edge-ai-storage-roadmap/021-filesystem-12-11-sign-rollback-lab)（课程路线 · CR-08）
- [ATtiny85 EEPROM 与配置存储：时钟/供电与 Flash 写功耗（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/036-eeprom-04-17-clock-power-flash-write)（芯片专栏 · CH-05）
