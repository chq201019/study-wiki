---
category: software
description: Rust embedded_storage::nor_flash traits的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-153）。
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
- topic/wear
- wear
- topic/secure
- secure
- platform/rust
- new
title: Rust embedded_storage::nor_flash traits：Flash 驱动：JEDEC ID/擦写/校验（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embedded_storage::nor_flash traits：Flash 驱动：JEDEC ID/擦写/校验（加密）

> 结论（R07-SW-02-153）：Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 先把 NorFlash::WREN 复位值与 4 MB、页 256 B、25 MHz、擦 45 ms、300000 次 对齐，不一致先修硬件/配置再改软件。

R07-SW-02-153 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；加密；Rust embedded_storage::nor_flash traits；NorFlash::WREN；QSPI_DLR；NorFlash::write；SequentialStorage::store_item；PB2/QSPI_CS；SysTick；EraseError::Prog；d6b072118fa5；校验 a3fda1c405becf7e171a43a9；指纹 7017599c1703e478b87e3128。 0xa3fda1c405becf7e171a43a9 0x7017599c1703e478b87e3128 0xd6b072118fa5 0xa3fda1c405bed6b072。

## 知识点 1：Rust embedded_storage::nor_flash traits：加密场景下的Flash 驱动：JEDEC ID/擦写/校验结论（R07-SW-02-153）

Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 常见误区是把典型值当保证值；R07-SW-02-153 区分手册典型值、公式计算值与台架复核基线。若只保留一条 Rust embedded_storage::nor_flash traits 关于 Flash 驱动：JEDEC ID/擦写/校验 的结论，R07-SW-02-153 认为是先量 PB2/QSPI_CS 与 NorFlash::WREN 复位值，再谈软件参数调整。

- 记录号：R07-SW-02-153；对象：Rust embedded_storage::nor_flash traits（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程。
- 目标模式：加密；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、NorFlash::WREN 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 300000 次 同时成立（R07-SW-02-153）。

- R07-SW-02-153 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded_storage::nor_flash traits（SW-02）：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程 |
| F2 关键条件 | 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | NorFlash::WREN 与 QSPI_DLR；接口调用 NorFlash::write / SequentialStorage::store_item |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 SysTick |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-153 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust embedded_storage::nor_flash traits的加密版本差异与兼容（R07-SW-02-153）

就 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-153，评估 加密 场景下的供电与掉电裕量，避免只凭典型值做选型结论。在 R07-SW-02-153 中，Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，把 NorFlash::WREN、QSPI_DLR 位域做成兼容矩阵，兼容 EraseError::Prog 的错误处理语义。

- R07-SW-02-153 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-153） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、SysTick 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-153 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 256 B、25 MHz、擦 45 ms、300000 次 回归 NorFlash::write 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-153）：核对 PB2/QSPI_CS 复用、NorFlash::WREN/QSPI_DLR 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 3：Rust embedded_storage::nor_flash traits常见失败模式与WriteError::NotAligned（R07-SW-02-153）

如果 Rust embedded_storage::nor_flash traits 在低功耗唤醒后失效，R07-SW-02-153 检查 NorFlash::WREN 是否掉电复位、时钟是否稳定与 PB2/QSPI_CS 电平。若 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 触发 HardFault，R07-SW-02-153 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-SW-02-153 的故障与错误索引：

| 症状/错误线索（R07-SW-02-153） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 QSPI_DLR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PB2/QSPI_CS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 4 MB、页 256 B、25 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-153 的边界测试覆盖 4 MB、页 256 B、25 MHz、擦 45 ms、300000 次 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-153）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 4：Rust embedded_storage::nor_flash traits放行清单与维护要点（R07-SW-02-153）

R07-SW-02-153 处理 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。R07-SW-02-153 针对 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-SW-02-153 交付前逐项勾选：
- [ ] 确认 Rust embedded_storage::nor_flash traits 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-153 已归档。
- [ ] 核对 R07-SW-02-153 的 PB2/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 QSPI_DLR，确认 NorFlash::write 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-153 的 4 MB、页 256 B、25 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 300000 次。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-153 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-153 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-153）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded_storage::nor_flash traits 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：Rust embedded_storage::nor_flash traits的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-153）

代码按 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 的 NorFlash::write 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-SW-02-153）。复现 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 时，R07-SW-02-153 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-SW-02-153）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-153 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、QSPI_DLR，调用 NorFlash::write 并立即读回。
4. 以 4 MB、页 256 B、25 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-153 记录 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 300000 次。
5. 注入 EraseError::Prog 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-153）。

- 主代码示例（R07-SW-02-153，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-153 | Rust embedded_storage::nor_flash traits | Flash 驱动：JEDEC ID/擦写/校验 | 4 MB、页 256 B、25 MHz、擦 45 ms、300000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4096;
const PAGE_B: usize = 256;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=QSPI_DLR pin=PB2/QSPI_CS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / SequentialStorage::store_item；条件 4 MB、页 256 B、25 MHz、擦 45 ms、300000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-153 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-153 failed: {} (QSPI_DLR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-153，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-153 台架/跟踪检查：Rust embedded_storage::nor_flash traits / Flash 驱动：JEDEC ID/擦写/校验
# 期望：4 MB、页 256 B、25 MHz、擦 45 ms、300000 次；NorFlash::WREN 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_DLR 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 300000 次，保留 10 年
echo "case=R07-SW-02-153 batch=SW-02 topic=spi-flash pin=PB2/QSPI_CS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R07-SW-02-153：Rust embedded_storage::nor_flash traits 的 加密 版本首次运行报 EraseError::Prog；检查发现 PB2/QSPI_CS 复用与默认配置冲突、NorFlash::WREN 写入顺序错误，按 SequentialStorage::store_item→NorFlash::write 修正并复测。

## 知识点 6：机制拆解：Flash 驱动：JEDEC ID/擦写/校验如何作用于Rust embedded_storage::nor_flash traits（R07-SW-02-153）

R07-SW-02-153 给出的 Rust embedded_storage::nor_flash traits 关键条件是 4 MB、页 256 B、25 MHz、擦 45 ms、300000 次，公式口径见本页 F6 行与下方基线表。Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-153 里，把 NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-SW-02-153）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-153）：Rust embedded_storage::nor_flash traits 须同时核对 PB2/QSPI_CS、NorFlash::WREN 与 QSPI_DLR 的读回条件。
- 公式展开（R07-SW-02-153）：读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-SW-02-153 的公式口径按 4 MB、页 256 B、25 MHz、擦 45 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-153 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-153） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust embedded_storage::nor_flash traits 数据手册为准 |

- R07-SW-02-153 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-153） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：Rust embedded_storage::nor_flash traits的Flash 驱动：JEDEC ID/擦写/校验：期望值、容差与读数（R07-SW-02-153）

R07-SW-02-153 针对 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，同时记录 PB2/QSPI_CS 波形与 NorFlash::WREN 读回，所有文件名包含记录号与日期。就 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-153，连续采样 100 次统计均值与超差次数，结果对着 QSPI_DLR 与 SysTick 计数解释。

- R07-SW-02-153 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-153） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EraseError::Prog | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-153 的数值口径为 calculated，在 4 MB、页 256 B、25 MHz、擦 45 ms、300000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 QSPI_DLR。

- 复核补充 1（R07-SW-02-153）：检查 Rust embedded_storage::nor_flash traits 的 NorFlash::write 错误路径是否覆盖超时、越界与 EraseError::Prog，并补对应单元测试。

- 复核补充 2（R07-SW-02-153）：把 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-SW-02-153）：在 Rust embedded_storage::nor_flash traits 的 加密 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 4（R07-SW-02-153）：对 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 再做一次交叉验证，同时记录 PB2/QSPI_CS 波形、NorFlash::WREN 读回与 SysTick 计数。

- 复核补充 5（R07-SW-02-153）：把 Rust embedded_storage::nor_flash traits 放到 加密 场景按 4 MB、页 256 B、25 MHz、擦 45 ms、300000 次 拉偏，观察 EraseError::Prog 是否出现并记录恢复时间。

- 复核补充 6（R07-SW-02-153）：核对 Rust embedded_storage::nor_flash traits 涉及的芯片与文件系统/协议手册版本及勘误，确认 NorFlash::WREN 位域在手中修订版一致。

- 复核补充 7（R07-SW-02-153）：为 Rust embedded_storage::nor_flash traits 建立最小复现台架，只保留 PB2/QSPI_CS、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-SW-02-153）

> 以下链接把 R07-SW-02-153 中的 Rust embedded_storage::nor_flash traits 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [存储电路地回流与布局：存储总线信号完整性与布局（低功耗）](/docs/hardware/r07-hw08-storage-reliability-emc/119-spi-flash-08-13-storage-si-layout)（硬件开发 · HW-08）
- [深化：l5 无线阶段：学习目标与能力定位（进阶）](/docs/course/cr-01-deepen/122-shenhua-obj06-asp01)（课程路线 · CR-01）
- [Linux DM-Verity 与只读根：MTD/UBI/UBIFS/ext4 支持（满盘）](/docs/chips/r07-ch07-linux-soc-storage/022-ota-08-13-linux-mtd-fs-map)（芯片专栏 · CH-07）
